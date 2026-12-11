# ml-intern-internal/gpt-350m-fineweb-edu-proof

## Resumen

GPT-350M FineWeb-Edu Proof es un checkpoint de un GPT de aproximadamente 355 millones de parametros entrenado desde cero por el autor `ml-intern-internal` sobre un subconjunto limitado por tokens del dataset FineWeb-Edu (configuracion `sample-10BT`). No es un modelo entrenado utilizable: la propia model card lo califica como una prueba de concepto de pipeline dentro de un presupuesto de computo reducido. El run cubre unos 50 millones de tokens unicos, aproximadamente el 0,25 % de los 20 mil millones de tokens que usaria un preentrenamiento completo, por lo que el autor advierte que debe esperarse una curva de perdida descendente limpia y no texto usable.

Arquitectura y tamano son los de un GPT-2 pequeno: 24 capas, `d_model` de 1024, 16 cabezas de atencion, longitud de contexto de 2048 tokens y tokenizador GPT-2. El interes del artefacto es metodologico, no de rendimiento: incluye el script de entrenamiento autocontenido (`train.py`) y un test de humo (`smoke.py`) que permiten reproducir el flujo completo de streaming y empaquetado de datos, entrenamiento en bf16 con atencion SDPA, registro en trackio y publicacion del checkpoint, todo ejecutable como trabajos de Hugging Face Jobs en una unica GPU L4.

En el momento de redactar esta ficha el repositorio acumula 0 descargas y 0 likes, y no se ha publicado ningun resultado de evaluacion. Cualquier uso en produccion, generacion de texto o evaluacion de capacidades queda fuera del alcance declarado del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (24 capas, d_model 1024, 16 cabezas) |
| Parametros totales | ~355 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (no se publican pesos cuantizados) |
| Idiomas soportados | no disponible (el dataset FineWeb-Edu es mayoritariamente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint estandar de Hugging Face; no se declaran GGUF ni otros formatos) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica: pila de 24 bloques transformer decoder-only con atencion multi-cabeza de 16 cabezas, dimension de modelo 1024 y contexto de 2048 tokens, con el tokenizador GPT-2. El entrenamiento se realiza en bf16 con autocast y atencion SDPA, y el script `train.py` hace streaming y empaquetado de FineWeb-Edu al vuelo, registra metricas en trackio y publica el checkpoint tanto al final como en un plazo de seguridad.

Los datos proceden de la configuracion `sample-10BT` de HuggingFaceFW/fineweb-edu, siguiendo el metodo del paper FineWeb-Edu (arXiv 2406.17557). El run procesa aproximadamente 50 millones de tokens unicos, alrededor del 0,25 % del objetivo de 20 mil millones de tokens de un preentrenamiento completo. No se documenta RLHF, DPO, ajuste fino supervisado ni ninguna innovacion de decodificacion o atencion lineal; el proposito declarado es unicamente validar el pipeline de entrenamiento.

## Capacidades

- Generacion de texto: no disponible de forma fiable; el autor indica explicitamente que no debe esperarse texto usable.
- Razonamiento, codigo y matematicas: no evaluados y sin capacidad practica esperable con 50 millones de tokens de entrenamiento.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Reproducibilidad del pipeline: el repositorio incluye `train.py` y `smoke.py` ejecutables como trabajos de Hugging Face Jobs.

## Casos de uso

- Reproduccion de un pipeline de preentrenamiento: el par `smoke.py` y `train.py` permite validar en una unica GPU L4 el flujo completo de streaming de datos, empaquetado, entrenamiento en bf16 y publicacion de checkpoints antes de escalar a un run real.
- Prueba de humo de infraestructura: `smoke.py` ejecuta 20 pasos con la forma de batch real y mide segundos por paso y memoria pico, util para dimensionar GPU y presupuesto de tiempo de un entrenamiento mayor.
- Docencia y formacion: sirve como ejemplo minimo y autocontenido de como se entrena un GPT pequeno desde cero con datos de calidad filtrada, sin dependencias de frameworks pesados.
- Validacion de integracion con trackio: el dashboard de perdida publicado permite comprobar el registro de metricas y el seguimiento de curvas de entrenamiento en un caso real.
- Benchmarking de throughput de hardware: los tiempos declarados (unos 20 minutos para el test de humo y unas 2,5 horas para el run de prueba en 1x L4) permiten comparar el rendimiento de distintas GPUs con la misma carga.
- Punto de partida para preentrenamiento continuado: la model card ofrece un flujo para continuar el entrenamiento sobre mas tokens de FineWeb-Edu, util para experimentar con presupuestos de computo crecientes.
- Verificacion de la cadena de publicacion en Hugging Face: el checkpoint demuestra el ciclo completo desde el script de entrenamiento hasta el repositorio del modelo con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la curva de perdida de entrenamiento, accesible en el dashboard de trackio enlazado por el autor, sin valores numericos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 355 millones de parametros, una estimacion orientativa en bf16 seria de aproximadamente 0,7 GB de pesos mas memoria de activaciones y cache KV para 2048 tokens; en cuantizacion de 8 bits rondaria los 0,4 GB y en 4 bits los 0,2 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: el autor valida el entrenamiento en una unica NVIDIA L4; para inferencia cualquier GPU consumer moderna seria suficiente por tamano, aunque la calidad del modelo no justifica su uso.
- Cabe en GPU consumer: si, por tamano, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un checkpoint estandar de Hugging Face seria tecnicamente cargable con transformers, pero sin garantia de utilidad.
- Latencia y throughput: no disponibles. El unico dato de rendimiento es el tiempo de entrenamiento (aproximadamente 2,5 horas en 1x L4 para el run de prueba).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-350M FineWeb-Edu Proof | ~355 M | 2048 | ~50 M tokens (0,25 % del objetivo) | Apache 2.0 | Hugging Face, 0 descargas |
| GPT-2 small (OpenAI) | 124 M | 1024 | ~40 mil millones de tokens | MIT | Hugging Face, ampliamente usado |
| GPT-2 medium (OpenAI) | 355 M | 1024 | ~40 mil millones de tokens | MIT | Hugging Face, ampliamente usado |
| Pythia-410M (EleutherAI) | 410 M | 2048 | ~300 mil millones de tokens | Apache 2.0 | Hugging Face, con checkpoints intermedios |

La comparacion relevante es por tamano y proposito: GPT-2 medium y Pythia-410M son modelos del mismo orden de parametros con entrenamiento completo, mientras que este checkpoint es un artefacto de validacion de pipeline con tres ordenes de magnitud menos de tokens vistos. No se dispone de resultados de benchmark propios para establecer una comparacion de rendimiento.

## Limitaciones y advertencias

- No es un modelo entrenado: el autor declara explicitamente que es una prueba de concepto y que no debe esperarse texto usable.
- Entrenamiento minimo: unos 50 millones de tokens unicos, el 0,25 % del objetivo de 20 mil millones, lo que deja el modelo en una fase muy temprana de la curva de perdida.
- Riesgo de alucinacion y salidas incoherentes: total, al no haber adquirido capacidad de modelado del lenguaje.
- Sesgos: no evaluados; FineWeb-Edu es un dataset filtrado por calidad educativa y predominantemente en ingles, con los sesgos propios de la web filtrada.
- Idiomas: no documentados; no hay garantia de comportamiento en castellano ni en otros idiomas.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero la ausencia de capacidades practicas hace irrelevante esa permission para produccion.
- Sin pesos cuantizados ni integraciones de despliegue documentadas.
- Sin evaluaciones, sin benchmarks y con 0 descargas: no existe evidencia externa de su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/gpt-350m-fineweb-edu-proof
- Script de entrenamiento: https://huggingface.co/ml-intern-internal/gpt-350m-fineweb-edu-proof/resolve/main/train.py
- Test de humo: https://huggingface.co/ml-intern-internal/gpt-350m-fineweb-edu-proof/resolve/main/smoke.py
- Dashboard de perdida (trackio): https://huggingface.co/spaces/GuillaumeSalouHF/gpt-350m-fineweb-edu-proof-trackio
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper FineWeb-Edu: https://arxiv.org/abs/2406.17557
