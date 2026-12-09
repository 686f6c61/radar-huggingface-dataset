# kepton0117/chrono-2021-sn38

## Resumen

chrono-2021-sn38 es un modelo de lenguaje causal de aproximadamente 2.018 millones de parametros (2,02B), desarrollado por el usuario kepton0117 para la subred 38 de Bittensor. Se trata de un continue-pretrain (CPT) de parametros completos sobre el modelo base anacoluthe89/chrono-2020, con un corte temporal de conocimiento fijado en el 31 de diciembre de 2021. El objetivo del proyecto es producir un modelo cronologicamente acotado, es decir, que no haya visto datos posteriores a 2021, lo que lo hace util para tareas de simulacion historica, evaluacion retroactiva o generacion de contenido con conocimiento estrictamente limitado a esa fecha.

El modelo emplea la arquitectura propietaria sn38-nanochrono, con 28 capas, dimension oculta de 1792 y una longitud de secuencia de 2048 tokens. El entrenamiento se realizo con 8 GPU H200 en paralelo de datos (DDP), optimizador AdamW y un total de aproximadamente 5.350 millones de tokens empaquetados. El checkpoint publicado corresponde al paso 4000 de entrenamiento, con una similitud coseno de 0,9294 frente al modelo base UID 131, lo que indica que se ha producido una divergencia sustancial respecto al punto de partida (el umbral de copia exige menos de 0,95).

La relevancia de este modelo radica en su enfoque de curacion temporal estricta: el autor advierte explicitamente de no usar dumps de FineWeb con nombre 'default' ni Wikipedia 20220301.en porque filtran datos de 2022 en adelante. Esto lo convierte en un caso de estudio interesante sobre control de contaminacion temporal en modelos de lenguaje, aunque su adopcion practica es muy limitada (21 descargas, 1 like) y su licencia "other" restringe el uso comercial sin aclaracion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | sn38-nanochrono (transformer causal, 28 capas, hidden 1792) |
| Parametros totales | 2.018.511.234 (2,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de la familia sn38-nanochrono, con 28 capas y dimension oculta de 1792. Se entreno mediante continue-pretrain de parametros completos (no LoRA, no instruction SFT) sobre el checkpoint anacoluthe89/chrono-2020 en el paso 633eb832c3de8eceb0b5bba1c5fb94faa8e777c6 (UID 131). La funcion de perdida es entropia cruzada estandar sobre tokens desplazados, con empaquetado de documentos concatenados y corte cada 2048 tokens, insertando EOS entre documentos.

El dataset de entrenamiento combino los ultimos cuatro dumps de FineWeb de 2021 (60%), FineWeb mas antiguo de 2017-2020 como replay (15%) y brimmann2/enwiki-dec2021 (25%), con un filtrado que elimino aproximadamente el 12,5% de documentos cortos, de navegacion o repetitivos. En total se empaquetaron 2.610.770 secuencias de 2048 tokens, es decir, unos 5.350 millones de tokens. Se uso AdamW con weight decay 0,1 y betas (0,9, 0,95), schedule de decaimiento coseno con 3% de warmup, y una tasa de aprendizaje de 1e-3, ya que valores de 1e-4 y 3e-4 dejaban el coseno estancado en aproximadamente 0,999. El entrenamiento se ejecuto en 8 GPU H200 con DDP, micro-batch de 16 por GPU y acumulacion de gradiente de 2, resultando en 524.288 tokens por paso.

## Capacidades

- Generacion de texto autoregresiva en modo causal LM, sin ajuste por instrucciones.
- Razonamiento y generacion de contenido con conocimiento acotado al corte de 2021-12-31.
- Capacidad multilingue: no disponible (no se documentan idiomas soportados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Simulacion de conocimiento historico: el modelo puede generar respuestas o narrativas que reflejen el estado del mundo a finales de 2021, util para evaluar como percibian los modelos los acontecimientos de esa epoca sin contaminacion posterior.
- Evaluacion de contaminacion temporal: sirve como referencia controlada para comparar con modelos de corte posterior y medir cuanto conocimiento nuevo aporta el entrenamiento adicional.
- Generacion de contenido retroactivo: redaccion de articulos, resumenes o ficcion ambientados en 2021 con vocabulario y referencias coherentes con ese ano.
- Investigacion en subredes Bittensor: el modelo y su receta (carpeta recipe/ con launcher, trainer, data build y filter) sirven como plantilla reproducible para participantes de la subred 38.
- Estudio de recetas de continue-pretrain: la documentacion detallada de hiperparametros (LR 1e-3, DDP en 8x H200, empaquetado a 2048 tokens) permite replicar el proceso en otros cortes temporales.
- Base para fine-tuning posterior: al ser un checkpoint CPT de parametros completos, puede servir como punto de partida para SFT o DPO en dominios especificos con restriccion temporal.
- Analisis de divergencia respecto al modelo base: la metrica de similitud coseno (0,9294) permite estudiar cuanto cambia un modelo tras 5.350 millones de tokens de CPT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la similitud coseno de 0,9294 frente al modelo base UID 131 en el paso 4000, que no constituye un benchmark de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 4 GB solo para pesos (2,02B parametros x 2 bytes), mas overhead de activaciones y cache KV segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits: alrededor de 1 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: el entrenamiento se realizo en 8x H200, pero para inferencia basta una GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) en cuantizacion o incluso FP16 con contexto corto.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas en FP16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), potencialmente llama.cpp u Ollama si se generan pesos GGUF (no publicados), y vLLM/TGI para servir en produccion (compatibilidad no verificada con la arquitectura sn38-nanochrono, que requiere el codigo sn38.architectures del repositorio GitHub).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chrono-2021-sn38 | 2,02B | 2048 | CPT con corte temporal 2021 | other | Hugging Face (21 descargas) |
| anacoluthe89/chrono-2020 | no disponible | no disponible | CPT con corte temporal 2020 (modelo base) | no disponible | Hugging Face |
| Modelos causales de ~2B genericos (p. ej. familia Qwen, Gemma) | ~2B | 4096-8192+ | Pretraining general + SFT | permisivas (Apache-2.0, Gemma) | Amplia disponibilidad |

La comparativa directa con modelos genericos de tamano similar es desfavorable en contexto (2048 frente a 4096-8192+) y en soporte de instrucciones, ya que chrono-2021-sn38 no ha pasado por SFT. Su ventaja unica es el control temporal estricto del conocimiento.

## Limitaciones y advertencias

- No es un modelo ajustado por instrucciones: no sigue instrucciones de forma fiable y puede requerir prompting few-shot o fine-tuning adicional.
- Riesgo de alucinacion elevado, especialmente en temas posteriores a 2021, donde el modelo carece de datos de entrenamiento y puede generar contenido inventado.
- Ventana de contexto limitada a 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idiomas soportados no documentados; el entrenamiento se basa en FineWeb (predominantemente ingles) y Wikipedia en ingles, por lo que el rendimiento en castellano es incierto.
- Licencia "other" sin texto explicito de permisos: el uso comercial no esta garantizado y requiere contactar con el autor.
- La arquitectura sn38-nanochrono requiere codigo personalizado (sn38.architectures del repositorio GitHub), lo que complica el despliegue en herramientas estandar como vLLM o TGI.
- Advertencia del autor sobre contaminacion temporal: no usar FineWeb 'default' ni Wikipedia 20220301.en al replicar el entrenamiento, ya que filtran datos de 2022 en adelante.
- Modelo con muy baja adopcion (21 descargas, 1 like) y sin benchmarks publicados, lo que limita la confianza en su calidad.
- Sesgos conocidos: no documentados, pero heredados del modelo base y de los corpus FineWeb/Wikipedia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kepton0117/chrono-2021-sn38
- Modelo base: https://huggingface.co/anacoluthe89/chrono-2020
- Dataset de entrenamiento: https://huggingface.co/datasets/kepton0117/sn38-train-2021
- Codigo del proyecto: https://github.com/kepton0117/sn38
