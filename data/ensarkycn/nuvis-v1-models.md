# EnsarKycn/nuvis-v1-models

## Resumen

Nüvis v1.0.0 es un paquete de pesos publicado por EnsarKycn (repositorio GitHub `kycn-creator/nuvis`) que implementa una plataforma local de OCR y traduccion de documentos impresos en turco otomano al turco moderno. El paquete agrupa dos componentes diferenciados: un modelo de reconocimiento de lineas de texto basado en un ajuste fino de `microsoft/trocr-base-stage1` (CER del 10,71 % en FP16 con CUDA) y un modelo de traduccion basado en un ajuste fino de `Qwen/Qwen2.5-3B-Instruct`, distribuido en cuantizaciones GGUF Q8_0 y Q4_K_M y acompanado de los adaptadores PEFT/LoRA originales.

El problema que resuelve es la digitalizacion y transliteracion de prensa y documentacion otomana impresa, un dominio con poca cobertura en modelos generalistas y con ortografia y vocabulario especificos. La relevancia actual radica en que combina un pipeline OCR + traduccion ejecutable en local con modelos de 3B parametros, lo que permite despliegue en hardware de consumo, y en que publica metricas de traduccion sobre un conjunto de validacion limpio de 399 ejemplos (chrF++ 75,46 y BLEU 61,07 en Q8_0).

El repositorio ocupa 6,9 GB e incluye pesos en safetensors y GGUF. El modelo base de traduccion esta sujeto a la Qwen Research License, mientras que el componente OCR hereda la licencia MIT de TrOCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) para traduccion; encoder-decoder TrOCR para OCR |
| Parametros totales | 3B en el modelo de traduccion (derivado de Qwen2.5-3B-Instruct); no disponible para el modelo OCR |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | GGUF Q8_0 (~3,1 GB) y Q4_K_M (~1,8 GB); OCR en CUDA FP16; adaptadores LoRA en precision de entrenamiento |
| Idiomas soportados | tr (turco moderno), ota (turco otomano) |
| Licencia | qwen-research para el modelo de traduccion y LoRA; MIT para el componente OCR; codigo fuente MIT |
| Formato de pesos | safetensors, GGUF, adaptadores PEFT/LoRA |

## Arquitectura y entrenamiento

El componente de traduccion ("Beyin v2") parte de `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only de 3.000 millones de parametros, y se ajusta mediante LoRA/PEFT sobre datos otomanos. Se distribuyen tres artefactos: los adaptadores LoRA originales, una cuantizacion GGUF Q8_0 de aproximadamente 3,1 GB y una Q4_K_M de aproximadamente 1,8 GB. El ajuste se realizo con los conjuntos `OttomanNLP/Akis-Ottoman-Dataset` y el diccionario `TurkOpenDataOrg/Ottoman2Turkish_dictionary`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

El componente OCR ("Goz") es un ajuste fino de `microsoft/trocr-base-stage1`, un modelo encoder-decoder especializado en reconocimiento de texto en imagen, entrenado sobre `asparius/ottoman-ocr-8k` para lineas de imprenta otomana. Se ejecuta en CUDA con precision FP16 y `use_cache=True`, y reporta un CER del 10,71 %. No se especifica la resolucion de entrada, el tamano del vocabulario de salida ni el esquema de aumentos de datos empleado.

## Capacidades

- Reconocimiento optico de caracteres sobre lineas de texto otomano impreso (no se indica soporte para manuscrito).
- Traduccion de turco otomano (ota) a turco moderno (tr) y generacion de texto conversacional en turco.
- Conversacion multi-turno heredada de la instruccion de Qwen2.5-3B-Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no verificado especificamente tras el ajuste LoRA).
- Capacidad de razonamiento multi-paso y uso como agente, sujeta a las capacidades del modelo base de 3B.
- Ejecucion local mediante Ollama (la model card incluye un `Modelfile.q8.example`) y mediante llama.cpp al estar en formato GGUF.
- Integracion con el pipeline de la aplicacion `app.py` del repositorio Nüvis para el flujo OCR + traduccion.

## Casos de uso

- Digitalizacion de archivo de prensa otomana: el pipeline aplica el modelo TrOCR linea a linea sobre escaneos y pasa la transcripcion al modelo de traduccion para obtener una version en turco moderno, reduciendo el trabajo manual de transliteracion en fondos documentales.
- Traduccion asistida de documentos legales o administrativos otomanos: el modelo Q8_0 ofrece chrF++ 75,46 sobre el conjunto de validacion, adecuado para una primera version que un revisor humano corrige despues.
- Procesamiento por lotes en servidor sin GPU dedicada: la cuantizacion Q4_K_M (~1,8 GB) permite ejecutar la traduccion en CPU o en GPU de gama baja con un rendimiento de 261,4 ms por ejemplo.
- Investigacion historica y linguistica: el modelo y el diccionario asociado sirven para construir corpus paralelos otomano-turco y para estudiar variacion ortografica.
- Despliegue en estaciones de trabajo de archivo o biblioteca: al ejecutarse en local con Ollama, no requiere enviar documentos a servicios externos, lo que facilita el cumplimiento de restricciones de custodia documental.
- Prototipado de asistentes de consulta sobre fondos otomanos: el modelo conversacional en turco puede responder preguntas sobre fragmentos transcritos y traducidos dentro de la misma aplicacion.
- Integracion en pipelines de digitalizacion masiva: el formato GGUF y la API compatible con endpoints permiten incorporar el modelo a flujos existentes basados en llama.cpp u Ollama.

## Benchmarks y rendimiento

| Metrica | Q8_0 | Q4_K_M |
|---|---|---|
| chrF++ (399 ejemplos de validacion limpia) | 75,46 | 74,62 |
| BLEU (399 ejemplos de validacion limpia) | 61,07 | 60,01 |
| Latencia por ejemplo | 332,5 ms | 261,4 ms |
| Tamano del archivo | ~3,1 GB | ~1,8 GB |

| Metrica OCR | Valor |
|---|---|
| CER (modelo TrOCR ajustado, CUDA FP16) | 10,71 % |

No se han publicado resultados de benchmarks comparativos con otros modelos otomanos en la informacion disponible. Las metricas de traduccion corresponden a un conjunto de validacion interno de 399 ejemplos y no a un benchmark publico estandar.

## Requisitos de hardware

- VRAM estimada para traduccion: aproximadamente 3,5-4 GB con Q8_0 y 2-2,5 GB con Q4_K_M, incluyendo overhead de contexto.
- VRAM estimada para OCR: no disponible; el modelo TrOCR-base en FP16 requiere del orden de 1-2 GB, aunque la cifra no se especifica en la informacion proporcionada.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070) para el pipeline completo; A100, H100 o L40S para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: si, con Q4_K_M en tarjetas de 4 GB y con Q8_0 en tarjetas de 6 GB o superiores.
- Opciones de despliegue: Ollama (la model card incluye `Modelfile.q8.example`), llama.cpp para los GGUF, y Transformers con PEFT para cargar los adaptadores LoRA sobre Qwen2.5-3B-Instruct.
- Latencia y throughput: 332,5 ms por ejemplo en Q8_0 y 261,4 ms por ejemplo en Q4_K_M segun la model card; no se especifica el hardware empleado en esas mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nüvis v1.0.0 (Beyin v2) | 3B | no disponible | Traduccion otomano-turco | qwen-research (no comercial) | Hugging Face, GGUF y LoRA |
| Qwen2.5-3B-Instruct | 3B | 32K (segun documentacion publica del modelo base) | Instrucciones generales multilingues | qwen-research | Hugging Face |
| TrOCR-base-stage1 | no disponible | no aplica | OCR de lineas en ingles | MIT | Hugging Face |

La comparativa con otros modelos especificos de turco otomano no esta disponible en la informacion proporcionada. Frente al Qwen2.5-3B-Instruct original, Nüvis anade ajuste LoRA sobre corpus otomanos y cuantizaciones GGUF listas para Ollama, a costa de heredar la restriccion no comercial de la licencia base.

## Limitaciones y advertencias

- Licencia: el modelo de traduccion y los adaptadores LoRA estan bajo Qwen Research License, restringida a uso de investigacion, educativo y no comercial; cualquier uso comercial queda sujeto a los terminos del modelo base Qwen.
- El componente OCR solo cubre texto impreso; no se declara soporte para manuscrito otomano ni para tipografias danadas o de baja calidad.
- El CER del 10,71 % implica que aproximadamente uno de cada diez caracteres puede requerir correccion manual, lo que desaconseja uso sin revision en contextos legales o patrimoniales criticos.
- Las metricas de traduccion proceden de 399 ejemplos de validacion interna, no de un benchmark publico independiente, por lo que pueden no generalizar a generos documentales no representados.
- Riesgo de alucinacion inherente a un modelo de 3B en traduccion de textos historicos con vocabulario arcaico y ortografia variable.
- Cobertura linguistica limitada a turco y turco otomano; no se garantiza calidad en otros idiomas.
- La longitud de contexto efectiva tras el ajuste LoRA no se documenta; conviene validar el comportamiento con documentos largos antes de produccion.
- El repositorio agrupa pesos de dos modelos con licencias distintas (qwen-research y MIT); es necesario separar ambos componentes al redistribuir.
- El tamano del repositorio (6,9 GB) incluye todas las variantes; descargar solo el archivo GGUF necesario reduce el consumo de disco y ancho de banda.
- No se documenta el hardware usado para las mediciones de latencia, por lo que los tiempos por ejemplo no son directamente extrapolables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EnsarKycn/nuvis-v1-models
- Repositorio de codigo fuente Nüvis: https://github.com/kycn-creator/nuvis
- Modelo base de traduccion: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base OCR: https://huggingface.co/microsoft/trocr-base-stage1
- Dataset OttomanNLP/Akis-Ottoman-Dataset: https://huggingface.co/datasets/OttomanNLP/Akis-Ottoman-Dataset
- Dataset asparius/ottoman-ocr-8k: https://huggingface.co/datasets/asparius/ottoman-ocr-8k
- Diccionario TurkOpenDataOrg/Ottoman2Turkish_dictionary: https://huggingface.co/datasets/TurkOpenDataOrg/Ottoman2Turkish_dictionary
- Licencia Qwen Research: https://huggingface.co/EnsarKycn/nuvis-v1-models/blob/main/LICENSE
