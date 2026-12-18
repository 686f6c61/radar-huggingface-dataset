# FiveC/diacriname-a2-adapters

## Resumen

DiacriName A2 adapters es un conjunto de adaptadores LoRA publicados por FiveC sobre el modelo base google/gemma-2-2b-it, orientados a un experimento de continued pretraining con dosis aleatorizadas. El objetivo del experimento es medir si la proporcion de nombres escritos con diacriticos en frases de Wikipedia en el idioma destino (vietnamita, espanol, checo y portugues) desplaza la probabilidad previa del modelo sobre la ortografia correcta y reduce la sobrecorreccion de nombres al traducir desde ingles.

Los adaptadores se entrenaron con LoRA de rango 256 sobre todas las proyecciones de atencion y MLP, con cinco epocas y un adaptador por epoca, en tres ejecuciones (dos semillas y un control de replay sin editar). Es un artefacto estrictamente de investigacion, con 0 descargas y 0 likes en el momento de la consulta, y su interes radica en la metodologia de dose-response aplicada a la ortografia de nombres propios, no en una aplicacion de produccion.

El modelo base, Gemma 2 2B instruct, es un transformer decoder-only de 2.000 millones de parametros con 8.000 tokens de contexto, licencia Gemma y pesos en safetensors. Los adaptadores anaden un pequeno numero de parametros entrenables en formato PEFT/LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 2 2B instruct) con adaptadores LoRA |
| Parametros totales | 2.000 millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.000 tokens en el modelo base (no se especifica para los adaptadores) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el modelo base admite fp16 y bf16 |
| Idiomas soportados | No disponibles de forma explicita; el experimento cubre vietnamita, espanol, checo y portugues como idiomas destino, e ingles como origen |
| Licencia | Gemma (uso de investigacion segun la model card) |
| Formato de pesos | Safetensors (adapter_model.safetensors) con configuracion PEFT (adapter_config.json) |

## Arquitectura y entrenamiento

El modelo base es Gemma 2 2B instruct, un transformer decoder-only de 2.000 millones de parametros. Sobre el se aplican adaptadores LoRA con rango r=256, alpha=512 y dropout 0,05 en todas las proyecciones de atencion y MLP. El entrenamiento usa AdamW con tasa de aprendizaje constante de 5e-5 tras un 3 % de warmup, tamano de lote efectivo 16, longitud maxima de 128 tokens y 5 epocas, generando un adaptador por epoca.

El diseno experimental es un dose-response aleatorizado: los tokens de nombre del benchmark DiacriName (vi, es, cs, pt) se asignaron con una proporcion del 0/25/50/75/100 % (o ninguna) de la grafia con diacriticos en frases de Wikipedia en el idioma destino. Se ejecutaron tres variantes: main/seed0 y main/seed1 (mismos datos, distinta semilla) y main/replay (control con texto de replay sin editar). Los adaptadores se entrenaron en bf16 sobre pesos fp16 del modelo base en la revision 299a8560bedf22ed1c72a8a11e7dce4a7f9f51f8. La estructura de carpetas es gemma-2-2b-it/main/<run>/ep<N>/, con train_meta.json adjunto en la epoca 5 que incluye hiperparametros, sha256 de los datos de entrenamiento y versiones de librerias.

## Capacidades

- Generacion de texto y traduccion automatica ingles-a-X (vi, es, cs, pt) heredadas del modelo base Gemma 2 2B instruct.
- Modelado de ortografia de nombres propios con diacriticos y estudio de sobrecorreccion en traduccion.
- Razonamiento y generacion de codigo basicos heredados del modelo base, aunque no son el foco del experimento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para estos adaptadores.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: el experimento trabaja con cuatro idiomas destino, pero no se documenta cobertura multilingue completa.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion sobre sesgos ortograficos en traduccion: los adaptadores permiten reproducir el experimento de dose-response y analizar como la proporcion de diacriticos en los datos de entrenamiento afecta a la probabilidad previa del modelo sobre la grafia de nombres propios.
- Evaluacion de sobrecorreccion de nombres: sirve para medir si el modelo anade diacriticos incorrectos a nombres que no los llevan al traducir desde ingles, comparando seed0, seed1 y replay.
- Estudio de continued pretraining con LoRA a gran rango: el ajuste r=256 sobre todas las proyecciones de atencion y MLP es un caso practico para analizar el coste y el efecto de adaptadores de alto rango en modelos de 2B.
- Reproducibilidad de experimentos: la inclusion de train_meta.json con sha256 de datos y versiones de librerias facilita replicar el entrenamiento en entornos de investigacion.
- Analisis de sensibilidad a la semilla: las ejecuciones seed0 y seed1 con los mismos datos permiten cuantificar la varianza entre semillas en tareas de ortografia.
- Control de replay: la variante replay, entrenada solo con texto sin editar, sirve como linea base para aislar el efecto de los datos modificados frente al efecto del propio continued pretraining.
- Prototipado de correccion ortografica de nombres en espanol, checo, portugues y vietnamita: los adaptadores pueden integrarse con PEFT y transformers para pruebas de laboratorio, no para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B en fp16 requiere aproximadamente 4-5 GB de VRAM; en cuantizacion de 8 bits alrededor de 2,5 GB y en 4 bits alrededor de 1,5-2 GB. Los adaptadores LoRA anaden una cantidad pequena de memoria adicional no cuantificada en la informacion disponible.
- GPU recomendadas: el modelo cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; para mayor throughput se pueden usar A100, H100 o L40S.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM en fp16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers con peft (carga directa de los adaptadores), vLLM con soporte LoRA, llama.cpp y Ollama para el modelo base convertido a GGUF; TGI como alternativa. Los adaptadores se cargan con PeftModel.from_pretrained indicando el subfolder correspondiente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiacriName A2 adapters (Gemma 2 2B + LoRA) | 2B base + LoRA r=256 | 8.000 tokens | Continued pretraining para diacriticos en traduccion | Gemma (investigacion) | Hugging Face, 0 descargas |
| google/gemma-2-2b-it | 2B | 8.000 tokens | Modelo instruct generalista | Gemma | Hugging Face, ampliamente usado |
| Gemma 2 9B instruct | 9B | 8.000 tokens | Modelo instruct de mayor tamano | Gemma | Hugging Face |
| Modelos de traduccion dedicados (p. ej. NLLB) | Variable | Variable | Traduccion multilingue | Variable | Hugging Face |

La comparativa se limita a modelos de la misma familia y categoria; no se dispone de datos de rendimiento de los adaptadores para comparar metricas concretas con alternativas.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente "Research use only"; no esta pensado para produccion.
- Licencia Gemma: el uso del modelo base y de los adaptadores esta sujeto a los Gemma Terms of Use, con restricciones que deben revisarse antes de cualquier uso comercial.
- Sin benchmarks publicados: no hay metricas de traduccion ni de precision ortografica que permitan evaluar su calidad frente a alternativas.
- Sesgos del modelo base: los adaptadores heredan los sesgos de Gemma 2 2B instruct, no documentados en la informacion disponible.
- Riesgo de alucinacion: presente en el modelo base; los adaptadores no lo mitigan y pueden alterar la distribucion de nombres de forma no controlada.
- Cobertura limitada: el experimento se restringe a cuatro idiomas destino (vi, es, cs, pt) y a nombres del benchmark DiacriName; no hay garantia de generalizacion a otros idiomas o dominios.
- Longitud de contexto: el modelo base tiene 8.000 tokens, insuficiente para documentos largos; los adaptadores se entrenaron con max 128 tokens, lo que puede degradar el comportamiento fuera de esa longitud.
- Sin datos de cuantizacion ni de latencia: no se documentan opciones de cuantizacion especificas para los adaptadores ni rendimiento en produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/FiveC/diacriname-a2-adapters
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Libreria PEFT: https://huggingface.co/docs/peft
- Libreria transformers: https://huggingface.co/docs/transformers
