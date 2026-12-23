# Lucasgitguy-co/Ultimate-OCR-v2-GGUF

## Resumen

Ultimate-OCR-v2-GGUF es la version cuantizada en formato GGUF del modelo Ultimate-OCR-v2, desarrollado por Lucasgitguy-co. Se trata de un modelo multimodal de tipo image-text-to-text especializado en reconocimiento optico de caracteres (OCR), con 752.393.024 parametros de pesos completos y un tamano de repositorio de 3,4 GB. El modelo esta etiquetado como derivado de Qwen3.5 y se distribuye bajo licencia Apache 2.0.

El modelo resuelve el problema de extraer texto de imagenes (escaneos, documentos) mediante un pipeline de vision-lenguaje que combina un modelo de lenguaje cuantizado con un proyector de vision (mmproj). Su relevancia actual radica en que permite ejecutar OCR basado en IA de forma local con llama.cpp, sin necesidad de infraestructura en la nube, gracias a las cuantizaciones dinamicas que reducen el tamano del modelo manteniendo baja divergencia KL respecto a BF16.

El autor ha publicado tambien una version MLX y una version original en BF16, ademas de una version posterior denominada Ultimate-OCR-4-GGUF. El modelo fue entrenado usando el dataset nielsr/funsd como referencia y dispone de scripts de entrenamiento y evaluacion en un repositorio de GitHub publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como qwen3.5, multimodal image-text-to-text) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M (versiones dinamicas con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo de lenguaje + mmproj para vision) |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la informacion disponible. El modelo esta etiquetado con el tag `qwen3.5` y se describe como un modelo image-text-to-text, lo que implica un componente de lenguaje (cuantizado en GGUF) acoplado a un proyector de vision (mmproj) que permite procesar imagenes junto con texto. El modelo base es Lucasgitguy-co/Ultimate-OCR-v2, del cual esta version GGUF es una cuantizacion.

El entrenamiento utilizo el dataset nielsr/funsd (form understanding in noisy scanned documents) como referencia. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el uso de cuantizaciones dinamicas con una importance matrix (imatrix.gguf) generada a partir del propio conjunto de calibracion del modelo, que asigna mas bits a los embeddings, la salida, la atencion V, el FFN down y los bloques de borde. Segun la model card, esto reduce la divergencia KL respecto a BF16 en texto no visto por la imatrix: por ejemplo, el Q4_K_M dinamico obtiene KLD de 0,017638 frente a 0,025324 del Q4_K_M plano, con un tamano de 516,5 MiB frente a 509,9 MiB. El autor indica que este metodo es propio y no esta afiliado a Unsloth. La calibracion y la divergencia KL se midieron solo con texto, por lo que la calidad imagen-a-texto no fue evaluada.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes y documentos escaneados.
- Generacion de texto a partir de imagenes (image-text-to-text).
- Procesamiento multimodal: entrada de imagen mas prompt de texto.
- Capacidad conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de ejecucion local mediante llama.cpp con `llama-mtmd-cli`.
- No se dispone de informacion sobre tool calling, razonamiento multi-paso, modo thinking, audio u otras capacidades especiales.
- Capacidad multilingue limitada al ingles segun el tag de idioma.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede extraer texto de escaneos (como los del dataset FUNSD) ejecutandose localmente con llama.cpp, lo que resulta adecuado para entornos con requisitos de privacidad donde no se quiere enviar documentos a la nube.
- Procesamiento de formularios: dado el uso del dataset FUNSD (form understanding in noisy scanned documents), el modelo es adecuado para extraer texto de formularios y documentos con ruido de escaneo.
- Automatizacion de archivo documental: integracion en pipelines que convierten imagenes de documentos en texto indexable, aprovechando el formato GGUF para despliegue en CPU o GPU de consumo.
- OCR en dispositivos con recursos limitados: las cuantizaciones Q3_K_M (427,8 MiB) y Q4_K_M (516,5 MiB) permiten ejecutar el modelo en hardware modesto, adecuado para estaciones de trabajo sin GPU dedicada.
- Procesamiento por lotes de imagenes en servidores: el modelo puede servir como componente de un pipeline de extraccion de texto en servidores con llama.cpp, con el proyector de vision (mmproj) acoplado.
- Prototipado de aplicaciones de lectura de documentos: gracias a la licencia Apache 2.0 y a la disponibilidad de scripts de entrenamiento y evaluacion en GitHub, es adecuado para experimentar y ajustar el modelo a dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye datos de divergencia KL de las cuantizaciones dinamicas respecto a BF16 en texto no visto por la imatrix:

| Archivo | MiB | KLD | Plain MiB | Plain KLD |
|---|---:|---:|---:|---:|
| Ultimate-OCR-v2-dyn-Q3_K_M.gguf | 427,8 | 0,063874 | 449,9 | 0,093761 |
| Ultimate-OCR-v2-dyn-Q4_K_M.gguf | 516,5 | 0,017638 | 509,9 | 0,025324 |
| Ultimate-OCR-v2-dyn-Q5_K_M.gguf | 634,8 | 0,003778 | 553,9 | 0,008512 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,43 GB para Q3_K_M, 0,52 GB para Q4_K_M y 0,63 GB para Q5_K_M (solo el modelo de lenguaje; hay que sumar el proyector de vision mmproj, cuyo tamano no se especifica).
- GPU recomendadas: no se especifican; por el tamano reducido, cualquier GPU consumer con al menos 1-2 GB de VRAM libre deberia ser suficiente, aunque no hay datos confirmados.
- Cabe en GPU consumer: si, dado el tamano de las cuantizaciones (menos de 1 GB para el modelo de lenguaje).
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` con los archivos `model.gguf` y `mmproj.gguf`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa con modelos similares. El propio autor publica versiones alternativas del mismo modelo (Ultimate-OCR-v2 original en BF16, Ultimate-OCR-v2-MLX y Ultimate-OCR-4-GGUF), pero no se incluyen especificaciones comparativas de terceros.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Ultimate-OCR-v2-GGUF | 752.393.024 | no disponible | apache-2.0 | GGUF |
| Ultimate-OCR-v2 (original) | no disponible | no disponible | apache-2.0 (segun repo base) | no disponible |
| Ultimate-OCR-v2-MLX | no disponible | no disponible | no disponible | MLX |
| Ultimate-OCR-4-GGUF | no disponible | no disponible | no disponible | GGUF |

## Limitaciones y advertencias

- El modelo esta etiquetado solo para ingles; no hay soporte multilingue confirmado.
- La calibracion de las cuantizaciones dinamicas y la medicion de divergencia KL se realizaron solo con texto, por lo que la calidad de imagen-a-texto de las versiones cuantizadas no fue evaluada.
- Riesgo de alucinacion en OCR: al ser un modelo generativo de vision-lenguaje, puede producir texto incorrecto en imagenes de baja calidad o con ruido; no hay datos de evaluacion que lo cuantifiquen.
- No se dispone de informacion sobre sesgos conocidos, longitud de contexto ni restricciones adicionales de licencia mas alla de Apache 2.0.
- El proyecto tiene 0 likes y 2082 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.
- Existe una version posterior (Ultimate-OCR-4-GGUF) indicada en la model card como `new_version`, lo que sugiere que esta version puede estar superada.
- El proyector de vision (mmproj) no se modifica en las cuantizaciones dinamicas y su tamano no se detalla.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-GGUF
- Hugging Face (modelo base): https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2
- Hugging Face (MLX): https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-MLX
- Hugging Face (nueva version): https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-GGUF
- Conjunto de calibracion: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2/tree/main/calibration
- Repositorio GitHub (codigo, entrenamiento y evaluacion): https://github.com/Gitguy268/ultimate-ocr-v2
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset: https://huggingface.co/datasets/nielsr/funsd
