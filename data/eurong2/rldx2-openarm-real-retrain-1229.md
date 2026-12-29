# Eurong2/rldx2-openarm-real-retrain-1229

## Resumen

`Eurong2/rldx2-openarm-real-retrain-1229` es un repositorio de checkpoints de politica robotica para el brazo manipulador OpenArm, publicado por el usuario Eurong2 el 29 de diciembre de 2026. El modelo forma parte de la familia RLDX-2 VWAM (vision-world-action model) y corresponde a un ciclo de reentrenamiento real sobre rollouts exitosos ejecutados en robot fisico el 22 de diciembre de 2026. El repositorio agrupa dos checkpoints distintos: un LoRA de accion rgb-only con dropout latente y un DiT de acciones rgb+render con ground truth.

El problema que aborda es el ajuste fino iterativo de politicas de manipulacion a partir de datos reales etiquetados como exitosos, con un esquema de bucle de reentrenamiento ("repeat loops") donde cada iteracion anade 1.000 pasos adicionales sobre el split de exito del dia. La relevancia es acotada: se trata de checkpoints de investigacion no evaluados todavia en hardware real, con 0 descargas y 0 likes en el momento de la ficha, y un tamano de repositorio de 190,7 GB que refleja el peso de los tensores de vision, render y difusion combinados.

La informacion disponible no incluye arquitectura completa, numero de parametros, longitud de contexto, idiomas ni licencia, por lo que las filas correspondientes de la tabla tecnica se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de acciones, con variante LoRA sobre backbone rgb-only; el autor cita "VWAM" (vision-world-action model) sin detallar el bloque base |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robotica, sin interfaz de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible explicitamente; el repo contiene carpetas por checkpoint (`rgb_render/succ1222_rgbdrop_lora_1k_plus1k` y `rgb_render/succ1222_rgb_render_gt_dit_10k_plus1k_plus1k`) e `openarm_index/` |

## Arquitectura y entrenamiento

El repositorio contiene dos checkpoints con esquemas de entrenamiento distintos. El primero, `succ1222_rgbdrop_lora_1k_plus1k`, parte de un LoRA de 1.000 iteraciones entrenado el 20 de diciembre sobre entrada rgb-only con dropout en el latente rgb, y recibe 1.000 pasos adicionales (segunda iteracion del bucle) usando exclusivamente los rollouts exitosos del 22 de diciembre: 4 episodios en total (2 botella, 1 caja de snacks, 1 pelota de tenis), repetidos 64 veces en el indice. El segundo, `succ1222_rgb_render_gt_dit_10k_plus1k_plus1k`, es un DiT de acciones sobre rgb + render con ground truth entrenado 10.000 iteraciones, mas 1.000 sobre exito del 19 de diciembre, mas 1.000 sobre exito del 22 de diciembre (tercera iteracion); usa 10 episodios (5 caja de snacks, 5 botella), tambien repetidos 64 veces.

La entrada combinada es rgb mas render del robot (el render generado por el propio simulador, etiquetado como "oursie"). En ambos indices, los episodios simulados se reservan como split de test held-out. El autor indica explicitamente que estos checkpoints no se han ejecutado aun en el robot fisico, por lo que no existen metricas de tasa de exito real. No se documentan datos de RLHF, DPO ni detalles sobre el numero de tokens o la composicion del corpus simulado de origen.

## Capacidades

- Generacion de acciones de manipulacion continua para el brazo OpenArm a partir de observaciones visuales.
- Condicionamiento multimodal sobre imagen rgb y render del robot en simulacion.
- Politica de difusion (DiT) de acciones o adaptador LoRA sobre backbone rgb-only segun el checkpoint elegido.
- Soporte de bucle de reentrenamiento iterativo: los checkpoints se encadenan con 1.000 pasos adicionales por iteracion sobre nuevos episodios exitosos.
- Indice de episodios (`openarm_index/`) con factor de repeticion 64 para ponderar datos de exito real.
- Servido mediante `rj/policy_server_openarm.py` con preset `rj_gen_attn_dit_rgb` (para el LoRA) o el flujo DiT correspondiente.
- No se declaran capacidades de lenguaje, tool calling, agentes, razonamiento multi-paso ni multilingues; es un modelo estrictamente de robotica.

## Casos de uso

- Manipulacion de objetos rigidos en laboratorio (botellas, cajas de snacks, pelotas de tenis): los checkpoints estan entrenados sobre exactamente esas categorias en 4 a 10 episodios reales, por lo que son adecuados para replicar esas tareas en el banco OpenArm antes de generalizar.
- Reentrenamiento iterativo con datos propios: el flujo documentado (1.000 pasos adicionales sobre exitos del dia) sirve como plantilla para quienes recojan rollouts reales y quieran aplicar fine-tuning incremental sin volver a entrenar desde cero.
- Investigacion sobre conditioning con render sintetico: la variante rgb+render GT DiT permite comparar el impacto de anadir el render del robot frente al rgb-only en la reconstruccion de acciones.
- Evaluacion de adaptadores LoRA con dropout latente: el primer checkpoint aislado permite medir la robustez del LoRA con `rgbdrop` cuando se le anaden solo 1.000 pasos de datos reales.
- Reproduccion de una pipeline de servicio de politica: el script `rj/policy_server_openarm.py` y el indice `openarm_index/` permiten montar un servidor de politica local con el checkpoint y el puerto indicados en la model card.
- Estudio de tecnicas de focalizacion en exito: la repeticion 64x de cada episodio exitoso sirve como referencia metodologica para entrenar politicas con datasets muy pequenos (4-10 episodios) en robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los checkpoints "Not run on the robot yet", por lo que no hay tasas de exito reales ni metricas de simulacion reportadas junto a este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 190,7 GB, lo que sugiere que el conjunto completo (ambos checkpoints + indice) no cabe en GPUs consumer; habria que descargar solo un subconjunto (`--include`) para reducir la huella.
- GPU recomendadas: no disponible en la documentacion. Por el tamano del repo y la presencia de DiT de difusion, se requiere al menos una GPU con 24 GB o superior y, para los pesos completos no cuantizados, GPUs de clase A100/H100; esto es una estimacion, no un requisito documentado.
- GPU consumer: no disponible. No hay confirmacion de que el modelo quepa en RTX 4090 ni en GPUs de gama media.
- Opciones de despliegue: servidor propio del autor, `rj/policy_server_openarm.py` (comando `python rj/policy_server_openarm.py <carpeta> 1000 <port>`), con `hf download` para obtener archivos. No se documentan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible en la informacion proporcionada. El repositorio no cita modelos comparables ni referencias a politicas VLA precursoras (por ejemplo, del linaje del autor) de las que se puedan extraer parametros, contexto, rendimiento o licencias. El aviso del autor sobre repositorios previos (`Eurong2/rldx2-openarm-real-retrain` y variantes `-<MMDD>`) indica una serie temporal de checkpoints del mismo proyecto, no alternativas comparables.

## Limitaciones y advertencias

- No validado en robot fisico: el autor declara que estos checkpoints no se han ejecutado en hardware real; no hay evidencia de tasa de exito fuera del split held-out simulado.
- Dataset extremadamente pequeno: 4 episodios para el LoRA y 10 para el DiT. Cualquier extrapolacion a tareas o condiciones de iluminacion/camara distintas es arriesgada.
- Cobertura de objetos limitada: solo caja de snacks, botella y pelota de tenis. No hay aprendizaje declarado para otras clases.
- Licencia no disponible: sin una licencia explicita, no se puede asumir uso comercial ni redistribucion; el modelo debe tratarse como uso de investigacion hasta que el autor la declare.
- Repositorio de un solo dia: la convencion del autor ("one repository per day") implica que estos checkpoints pueden quedar rapidamente obsoletos frente a versiones posteriores con mas datos reales.
- Riesgo de sobreajuste al render sintetico: la variante rgb+render depende de una renderizacion "oursie" que el modelo no podra obtener fuera de simulacion; la variante LoRA rgb-only es la que el autor recomienda para despliegue con preset `rj_gen_attn_dit_rgb`.
- Sin metricas ni informes de fallos: no se documentan limites de latencia, tasas de fallo de agarre ni condiciones de seguridad; procede validar con las protecciones hardware habituales en brazos manipuladores.
- Repositorio muy pesado (190,7 GB): descargar el repo completo sin `--include` puede no ser viable en muchos entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eurong2/rldx2-openarm-real-retrain-1229
- Codigo del proyecto (openarm-mine): https://github.com/EuroMinyoung186/openarm-mine
- Repositorios previos de la serie (referenciados en la model card): `Eurong2/rldx2-openarm-real-retrain` y `Eurong2/rldx2-openarm-real-retrain-<MMDD>`
- Paper, blog y demo: no disponibles en la informacion proporcionada.
