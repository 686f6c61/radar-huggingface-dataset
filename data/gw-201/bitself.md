# Gw-201/BitSelf

## Resumen

BitSelf es un modelo de generacion de texto de 7.615.616.512 parametros (~7,6 mil millones) basado en la arquitectura Qwen2 de Alibaba Cloud, publicado por el usuario Gw-201 en Hugging Face. Se presenta como un asistente de programacion obtenido mediante fine-tuning supervisado sobre un subconjunto de 398 ejemplos en Python del dataset `iamtarun/python_code_instructions_18k_alpaca`, durante 1 epoca.

El modelo se distribuye en formato transformers con pesos safetensors, licencia Apache 2.0 y una etiqueta de pipeline de generacion de texto con estilo conversacional. El repositorio ocupa 15,2 GB, lo que apunta a pesos en precision de 16 bits (o multiples artefactos derivados) para un tamano de ~7,6B parametros.

Su relevancia es limitada pero ilustrativa: se trata de un experimento de fine-tuning muy ligero (398 ejemplos, 1 epoca) que el propio autor declara no haber evaluado con benchmarks. Es util como ejemplo de adaptacion minima de un modelo base Qwen2 y como caso de estudio de los riesgos de publicar checkpoints sin evaluacion. La model card esta redactada en indonesio y reconoce explicitamente la herencia Apache 2.0 de Alibaba Cloud, indicando que los pesos y la configuracion han sido modificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (según tag `qwen2` y `library_name: transformers`) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no declarada en la model card; depende de la configuracion Qwen2 heredada) |
| Tipos de cuantizacion | no disponible (el repo solo lista safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 15,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Dataset de entrenamiento | iamtarun/python_code_instructions_18k_alpaca (subconjunto de 398 ejemplos Python) |
| Epocas de entrenamiento | 1 |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura Qwen2 (transformer decoder-only con atencion completa y RoPE, tal como corresponde a la familia Qwen2), con ~7,6B parametros totales. No se declara configuracion adicional (numero de capas, dimensiones, cabezas ni ventana de contexto) en la informacion disponible.

El entrenamiento consiste en un fine-tuning supervisado sobre 398 ejemplos de instrucciones de codigo Python extraidos de `iamtarun/python_code_instructions_18k_alpaca`, durante 1 epoca. La model card no documenta hiperparametros (learning rate, batch size, precision, hardware), ni si hubo RLHF, DPO o cualquier etapa posterior. Tampoco se indica si se modifico la longitud de contexto o la configuracion del tokenizador. El autor reconoce que los pesos y la configuracion fueron modificados respecto al modelo original Apache 2.0 de Alibaba Cloud.

## Capacidades

- Generacion de texto conversacional con etiqueta `conversational` en el pipeline.
- Generacion de codigo Python: es el dominio del dataset de fine-tuning (instrucciones de codigo).
- No hay evidencia publicada de soporte de tool calling / function calling.
- No hay evidencia publicada de capacidades de agentes o razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues; los idiomas no estan declarados.
- No hay informacion sobre modo de razonamiento, vision ni audio.
- Capacidad de seguir instrucciones: no evaluada; con 398 ejemplos y 1 epoca, el ajuste de instrucciones es marginal.

## Casos de uso

- Prototipado rapido de asistentes de codigo Python en entornos de investigacion: sirve como punto de partida para experimentar con fine-tuning ligero sobre Qwen2 y comparar curvas de adaptacion con subconjuntos pequenos (398 ejemplos).
- Generacion de fragmentos de codigo Python en demos internas: el modelo hereda la capacidad generativa del Qwen2 base, reforzada ligeramente en instrucciones Python, adecuado para pruebas de concepto no criticas.
- Estudio de sobreajuste y olvido catastrofico: con solo 1 epoca y 398 ejemplos, es un caso util para medir cuanto se degrada el modelo base en tareas generales tras un ajuste minimo.
- Ejemplo docente de publicacion de modelos: util para ilustrar buenas y malas practicas en model cards (ausencia de benchmarks, idiomas no declarados, contexto no especificado).
- Base para pipelines de evaluacion: se puede integrar en `text-generation-inference` o `transformers` para tests automaticos de generacion de codigo sin esperar calidad de produccion.
- Generacion de texto general de baja exigencia: al heredar el backbone Qwen2, puede producir texto conversacional basico siempre que se asuma la falta de evaluacion y de garantias de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "Belum diuji dengan benchmark" (no probado con benchmarks).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~15,2 GB para pesos, mas overhead de activaciones y cache KV; en la practica, se recomienda una GPU con 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: ~8 GB; en 4 bits: ~4-5 GB (las cuantizaciones no estan publicadas en el repo, habria que generarlas con herramientas externas).
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp16; RTX 4090 (24 GB) para fp16 con margen ajustado; RTX 3090/4080 para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 con fp16 (24 GB) y en GPUs de 8-12 GB con cuantizacion 8/4 bits generada por el usuario.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (etiqueta `text-generation-inference`), `vLLM` y `llama.cpp`/`Ollama` tras conversion a GGUF (no se distribuyen GGUF en el repo).
- Latencia y throughput estimados: no disponible (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BitSelf (Gw-201) | ~7,6B (Qwen2) | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen2-7B (Alibaba Cloud) | ~7,6B | 32K (segun documentacion del modelo base) | Si, benchmarks publicados por Alibaba | Apache 2.0 | Amplia distribucion en Hugging Face |
| Qwen2.5-Coder-7B (Alibaba Cloud) | ~7,6B | 32K+ (segun documentacion) | Si, benchmarks publicados | Apache 2.0 | Amplia distribucion en Hugging Face |

No hay datos de rendimiento de BitSelf que permitan comparar numericamente. Frente al Qwen2-7B base del que deriva, BitSelf anade un fine-tuning muy pequeno (398 ejemplos, 1 epoca) sin evaluacion; frente a Qwen2.5-Coder-7B, especializado en codigo con corpus masivo, la diferencia de datos de entrenamiento en tareas de codigo es de varios ordenes de magnitud.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay benchmarks publicados, por lo que no existe garantia de que el fine-tuning haya mejorado el modelo base; podria incluso haber degradado capacidades generales por olvido catastrofico.
- Dataset de entrenamiento muy reducido (398 ejemplos, 1 epoca): el ajuste de instrucciones y estilo es marginal y probablemente sesgado hacia los patrones del subconjunto.
- Riesgo alto de alucinacion en codigo y texto: sin evaluacion y con una base de datos tan pequena, la probabilidad de generar APIs, funciones o librerias inexistentes es significativa.
- Idiomas no declarados: la model card esta en indonesio, pero no se especifica que idiomas maneja el modelo.
- Longitud de contexto no especificada: no se documenta si se ha modificado el contexto del Qwen2 base; hay que verificar `config.json` antes de usarlo en produccion.
- Licencia Apache 2.0 heredada con modificaciones: el autor indica que pesos y configuracion fueron modificados respecto al modelo original de Alibaba Cloud; conviene conservar el archivo LICENSE y verificar cumplimiento de atribucion.
- Repositorio sin traccion (0 descargas, 0 likes en el momento de la consulta): no hay comunidad que haya validado el modelo.
- El nombre de la libreria (`transformers`) y las etiquetas sugieren compatibilidad con el ecosistema, pero no se garantiza que la configuracion de Qwen2 este completa o correctamente parametrizada para servidores de inferencia como TGI o vLLM.
- No apto para uso en produccion sin validacion propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/Gw-201/BitSelf
- Dataset de entrenamiento: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Documentacion de Qwen2 (modelo base referenciado en la model card): https://huggingface.co/Qwen/Qwen2-7B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
