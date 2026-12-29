# Nanthasit/sakthai-coder-1.5b

## Resumen
SakThai Coder 1.5B es, segun la propia model card, una copia en GGUF del modelo Qwen2.5-Coder-1.5B-Instruct de Qwen (Alibaba Cloud), concretamente el archivo `qwen2.5-coder-1.5b-instruct-q4_k_m.gguf`, replicado byte a byte. No se trata de un modelo entrenado ni afinado por SakThai: la ficha original llegó a describirlo erroneamente como un ajuste propio con datos y puntuaciones SakThai, y fue corregida el 25 de diciembre de 2026. El repositorio se mantiene únicamente para que sigan funcionando enlaces y descargas existentes; para proyectos nuevos la model card recomienda acudir a la página de Qwen.

El modelo resuelve tareas de generacion de codigo de baja latencia en entornos con recursos muy limitados (portatiles, CPUs, GPUs de gama de entrada), gracias a sus 1.777.088.000 parametros y a una cuantizacion Q4_K_M de 1,1 GB que cabe en memoria RAM convencional. Es relevante ahora como artefacto de distribucion ligero y compatible con llama.cpp, pero su valor tecnico procede integramente del modelo base de Qwen, no del repositorio que lo aloja.

El contexto, el entrenamiento y el rendimiento son los del modelo base Qwen2.5-Coder-1.5B-Instruct; en esta ficha se indica "no disponible" en cualquier dato que la informacion proporcionada no detalle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en los metadatos; el ejemplo de la model card usa `-c 4096` |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo `qwen2.5-coder-1.5b-instruct-q4_k_m.gguf`, 1,1 GB) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (de Qwen) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
No hay informacion detallada sobre la arquitectura interna en la documentacion proporcionada, salvo que se trata de un modelo de la familia Qwen2.5-Coder (transformer decoder-only con atencion causal, segun la convencion de la familia) y que el artefacto publicado es una conversion a GGUF con cuantizacion Q4_K_M. El modelo base es Qwen/Qwen2.5-Coder-1.5B-Instruct, desarrollado por Qwen (Alibaba Cloud).

Tampoco se documentan en esta ficha el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o instruction tuning especificas. La model card unicamente declara la relacion de cuantizacion con el modelo base (`base_model_relation: quantized`) y la equivalencia byte a byte con el archivo publicado por Qwen. No se debe atribuir a este repositorio ningun proceso de entrenamiento, ajuste fino ni datos propios de SakThai.

## Capacidades
- Generacion de texto y codigo en ingles, orientada a completados y explicaciones breves segun la propia model card.
- Razonamiento de codigo y asistencia a la programacion (herencia de Qwen2.5-Coder-1.5B-Instruct; sin detalle de benchmarks en la informacion disponible).
- Conversacion basica en formato instruct (tag `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints (`endpoints_compatible`) y con el pipeline `text-generation` de Hugging Face.
- Ejecucion mediante llama.cpp / llama-server con soporte de plantilla Jinja (`--jinja`), lo que habilita el formato de chat del modelo.
- Tool calling: la model card no lo atribuye a este archivo y remite explicitamente a SakThai 3B v8.1 para ese uso.
- Capacidades multimodales (vision, audio): no disponibles.
- Capacidades de agente o razonamiento multi-paso: no documentadas en la informacion proporcionada.

## Casos de uso
- Autocompletado de codigo en portatil: con 1,1 GB en Q4_K_M y ejecucion via llama-server con `-c 4096`, el modelo permite sugerencias y completados locales sin GPU dedicada, adecuado para editores ligeros en equipos de gama baja.
- Explicacion de fragmentos de codigo: el formato instruct permite pedir explicaciones en ingles de funciones o errores concretos; util como asistente de estudio en entornos sin conexion.
- Integracion en pipelines existentes que ya apuntan a este repositorio: al mantenerse los enlaces y descargas, los scripts que referencian `Nanthasit/sakthai-coder-1.5b` siguen funcionando sin cambios.
- Prototipado rapido de demos con llama.cpp: el archivo GGUF Q4_K_M se carga con `llama-server -m ... --jinja`, lo que permite levantar un endpoint de generacion de codigo en minutos para pruebas internas.
- Generacion de codigo en CPU para entornos aislados: al no requerir GPU dedicada, encaja en maquinas virtuales o contenedores con RAM limitada donde no hay acelerador disponible.
- Base para experimentos de evaluacion comparativa de cuantizaciones: al ser identico byte a byte al GGUF oficial de Qwen, sirve como referencia de la cuantizacion Q4_K_M de 1.5B para medir latencia y consumo de memoria.
- Educacion y laboratorios docentes: permite mostrar inferencia local con GGUF y llama.cpp sin infraestructura de GPU, en el contexto de asignaturas de sistemas o IA aplicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card corregida retira explicitamente las puntuaciones que una version anterior atribuia erroneamente al repositorio y no aporta metricas propias. Cualquier benchmark consultable debe buscarse en la documentacion oficial de Qwen/Qwen2.5-Coder-1.5B-Instruct.

## Requisitos de hardware
- VRAM/RAM para inferencia: aproximadamente 1,1-1,3 GB con el archivo Q4_K_M de 1,1 GB, mas margen para el contexto (la model card usa 4096 tokens en su ejemplo).
- Cabe en cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090), con holgura sobrada; tambien en iGPUs y CPU.
- GPU profesionales (A100, H100, L40S): compatibles, aunque el modelo es pequeno y no aprovecha su capacidad; son opciones sobredimensionadas.
- Despliegue: llama.cpp / llama-server (`-m <archivo>.gguf -c 4096 --jinja`), Ollama y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` indica compatibilidad con el servicio de inference endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamaño del repositorio: 1,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Coder 1.5B (este repo) | 1.777.088.000 | no disponible (ejemplo con 4096) | GGUF Q4_K_M | Apache 2.0 | Hugging Face (Nanthasit/sakthai-coder-1.5b) |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1,5B (segun nombre) | no disponible | safetensors | Apache 2.0 | Hugging Face (oficial) |
| Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF | 1,5B (segun nombre) | no disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Hugging Face (oficial) |
| Nanthasit/sakthai-context-3b-merged-v8.1 | 3B (segun nombre) | no disponible | no disponible | no disponible | Hugging Face; recomendado por la model card para tool calling |

Observacion: el archivo de este repositorio es byte a byte identico a `qwen2.5-coder-1.5b-instruct-q4_k_m.gguf` de la pagina oficial de Qwen, por lo que la comparacion tecnica con el modelo oficial es una equivalencia exacta en pesos y cuantizacion.

## Limitaciones y advertencias
- No es un modelo propio de SakThai: la model card corrige una atribucion erronea anterior y pide usar la pagina de Qwen para proyectos nuevos.
- Idiomas: solo se declara ingles (`en`); el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Contexto: la longitud de contexto oficial no figura en los metadatos; el ejemplo de la model card usa 4096, pero debe verificarse en la ficha de Qwen antes de disenar aplicaciones con ventanas largas.
- Alucinacion de codigo: como cualquier modelo de 1,5B, puede generar APIs inexistentes o fragmentos plausibles pero incorrectos; requiere revision humana y tests antes de usar en produccion.
- Tool calling y agentes: la propia model card no lo atribuye a este archivo y redirige a SakThai 3B v8.1 para ese caso de uso.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribucion y aviso de licencia; al provenir de Qwen, deben respetarse los terminos del modelo base.
- Repositorio mantenido por compatibilidad: no debe asumirse soporte, actualizaciones ni mantenimiento activo; el canal vigente es la pagina oficial de Qwen.
- Cualquier puntuacion de benchmark atribuida a este repositorio en versiones previas de la ficha debe considerarse invalida.

## Enlaces
- Hugging Face (repositorio): https://huggingface.co/Nanthasit/sakthai-coder-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF
- Modelo recomendado para tool calling: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
