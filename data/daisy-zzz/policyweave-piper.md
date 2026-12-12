# daisy-zzz/policyweave-piper

## Resumen

PolicyWeave Piper es un conjunto de checkpoints de inferencia para el control de robots manipuladores, publicado por el usuario daisy-zzz dentro del proyecto PolicyWeave (rama `piper`). No se trata de un modelo de lenguaje generativo, sino de una colección de políticas de accion (vision-language-action) orientadas a tareas fisicas concretas con un brazo robotico Piper. El repositorio combina una base compartida adaptada a Piper, cuatro adaptadores expertos GR00T para tareas especificas (ajustar botella, apilar bloque, pulsar boton y colocar taza) y una politica conjunta pi0.5 entrenada para las cuatro tareas.

La relevancia del artefacto es practica: empaqueta pesos de inferencia verificables mediante manifiesto SHA-256, sin estados de optimizador ni demostraciones crudas, y ofrece varias estrategias de mezcla de adaptadores (dynamic_merge, WA, Core+TIES, Core+TSV, Core+ISO). La politica pi0.5 se entrega autocontenida con base convertida, tokenizador, normalizacion y prompts de tarea exactos, en aproximadamente 13,9 GB.

El repositorio completo ocupa 29,2 GB y usa la libreria `policyweave`. La model card advierte explicitamente de que los pesos son experimentales y no estan certificados para operacion robotica sin supervision. No se declaran licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas vision-language-action: base compartida GR00T adaptada a Piper y politica pi0.5 con VLM congelado y LoRA |
| Parametros totales | no disponible (la release pi0.5 incluye 334 tensores de parametros entrenados; no se indica el total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 para la base congelada; LoRA y pesos densos FP32 retenidos por separado; no se documentan otros formatos |
| Idiomas soportados | no disponible (modelo robotico; los prompts de tarea son texto) |
| Licencia | no disponible (los artefactos GR00T, pi0.5 y tokenizador quedan sujetos a los terminos upstream) |
| Formato de pesos | safetensors (tag del repositorio), con `manifest.json` y manifiesto SHA-256 |

## Arquitectura y entrenamiento

El componente principal, `pi05/`, es una politica conjunta entrenada durante 30.000 pasos sobre 51 episodios por tarea de cuatro tareas (adjust_bottle, stack_block, press_button, place_cup). El entrenamiento uso batch fisico de 256 sin acumulacion de gradientes, un VLM congelado y LoRA de rango 8 y alpha 16 sobre la atencion y las FFN de accion. Se entrenaron por completo la entrada y salida de accion, el MLP temporal y las AdaRMSNorm. La release incluye la base original pi05 convertida, los 334 tensores entrenados, normalizacion, tokenizador, prompts exactos de tarea, configuracion de inferencia y manifiesto SHA-256.

Los expertos GR00T contienen unicamente su adaptador de inferencia verificado a 10.000 pasos, configuracion y metadatos de normalizacion compartida; requieren la base compartida adaptada a Piper, publicada por separado. La inferencia de pi0.5 usa dos camaras RGB con redimensionado y padding que preserva aspecto hasta 224x224, reglas exactas de token de estado y normalizacion q01/q99, y 10 pasos de Euler por defecto. La salida son objetivos absolutos de articulacion y pinza de 16x7 en radianes y metros. El banco de politicas soporta inferencia individual y varias tecnicas de mezcla de adaptadores; la base compartida GR00T no se usa en coentrenamiento.

## Capacidades

- Control de robot manipulador de un solo brazo: genera acciones absolutas de 7 dimensiones (articulaciones y pinza) a partir de observaciones visuales y de estado.
- Politica multi-tarea: la version pi0.5 cubre conjuntamente ajustar botella, apilar bloque, pulsar boton y colocar taza.
- Especialistas por tarea: cuatro adaptadores GR00T independientes para las mismas tareas.
- Mezcla de adaptadores: soporta `dynamic_merge`, Weight Averaging (WA), Core+TIES, Core+TSV y Core+ISO.
- Entrada multimodal: dos camaras RGB mas token de estado con normalizacion fija.
- Servidor HTTP de inferencia (`policyweave.piper_server`) para integracion con un cliente robotico de un solo brazo.
- Ejecucion en modo dry-run por defecto, sin comandos motores reales.
- No se documentan capacidades de generacion de texto libre, tool calling, agentes conversacionales ni audio.

## Casos de uso

- Manipulacion de laboratorio con brazo Piper: desplegar el experto `adjust_bottle` para tareas de ajuste de objetos cilindricos, usando la base compartida y el adaptador verificado a 10.000 pasos.
- Ensamblaje simple de bloques: emplear `stack_block` para apilar piezas en entornos controlados, con camaras calibradas y limites fisicos verificados.
- Interaccion con paneles o botones: usar `press_button` en pruebas de pulsacion repetible dentro de un banco de pruebas.
- Pick-and-place de vajilla: desplegar `place_cup` para colocar tazas en posiciones predefinidas.
- Politica unica multi-tarea: usar pi0.5 cuando se quiera un solo checkpoint que cubra las cuatro tareas, simplificando el mantenimiento del pipeline.
- Investigacion en mezcla de politicas: evaluar `dynamic_merge`, TIES, TSV o ISO combinando expertos y midiendo exito por tarea en un entorno simulado o de laboratorio.
- Validacion de infraestructura robotica: usar el servidor HTTP y el smoke test `smoke_pi05_piper.py` para verificar camaras, unidades y limites antes de habilitar ejecucion real.
- Reproducibilidad de despliegues: descargar con `download_piper_checkpoints.py` y verificar cada archivo contra el manifiesto SHA-256 fijado a una revision concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica el numero de pasos de entrenamiento (30.000 para pi0.5 y 10.000 para cada experto GR00T) y el numero de episodios (51 por tarea), sin tasas de exito ni metricas de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la release pi0.5 ocupa aproximadamente 13,9 GB en disco y el repositorio completo 29,2 GB, por lo que se requiere una GPU con memoria suficiente para la base BF16 mas los pesos FP32 y LoRA retenidos.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del artefacto, se necesita una GPU de clase profesional (A100, H100 o similar) o una consumer de gama alta con memoria suficiente.
- Compatibilidad con GPU consumer: no confirmada; depende de la VRAM necesaria para la base y los pesos adicionales.
- Opciones de despliegue: servidor propio `policyweave.piper_server` con entorno Python 3.11 y CUDA, revision de OpenPI `215abfb217dbac7d5f1273282331b9b1866c0479` y parche de Transformers 4.53.2. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la inferencia usa 10 pasos de Euler por defecto, configurable con `--denoising-steps`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolicyWeave Piper (pi0.5 + expertos GR00T) | VLA robotico con LoRA | no disponible | no disponible | no disponible | Hugging Face, repo de 29,2 GB |
| pi0.5 original (OpenPI) | VLA robotico | no disponible en la informacion | no disponible | sujeta a terminos upstream | Referenciado como base convertida |
| GR00T upstream | VLA robotico | no disponible en la informacion | no disponible | sujeta a terminos upstream | Referenciado como base compartida |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos experimentales: la model card indica que no estan certificados para operacion robotica sin supervision.
- Ejecucion en dry-run por defecto: requiere verificacion manual de mapeo de camaras, unidades y limites fisicos antes de habilitar comandos reales.
- Acciones absolutas de 7D en radianes y metros: un mapeo incorrecto de camaras o unidades puede producir movimientos peligrosos.
- Dependencia de la base compartida: los expertos GR00T no funcionan sin la base adaptada a Piper, publicada por separado.
- Entorno de despliegue fragil: requiere Python 3.11, CUDA, una revision concreta de OpenPI y un parche especifico de Transformers 4.53.2.
- Sin datos de licencia: no se declara licencia del repositorio; los artefactos GR00T, pi0.5 y tokenizador quedan sujetos a sus terminos upstream, lo que condiciona el uso comercial.
- Sin benchmarks publicados: no hay tasas de exito ni evaluaciones independientes que permitan estimar fiabilidad.
- Cobertura limitada: solo cuatro tareas y un brazo Piper; no se documentan capacidades generales ni multilingues.
- Riesgo de sobreajuste a las condiciones de entrenamiento: 51 episodios por tarea y un unico montaje de camaras.
- Disponibilidad condicionada: el propio autor advierte que `manifest.json` es el registro autoritativo y que una entrada pendiente no implica pesos utilizables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/daisy-zzz/policyweave-piper
- Codigo fuente (rama piper): https://github.com/Daisy-zzz/PolicyWeave/tree/piper
- Guia de despliegue general: https://github.com/Daisy-zzz/PolicyWeave/blob/piper/docs/PIPER.md
- Guia de despliegue pi0.5: https://github.com/Daisy-zzz/PolicyWeave/blob/piper/docs/PIPER_PI05.md
- OpenPI (revision referenciada): revision `215abfb217dbac7d5f1273282331b9b1866c0479`
