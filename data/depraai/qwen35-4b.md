# DepraAI/qwen35-4b

## Resumen

DepraAI/qwen35-4b es un repositorio espejo (mirror) del modelo Qwen3.5 4B en formato GGUF, publicado por el usuario DepraAI con el objetivo de que la aplicacion BekAI pueda descargar el archivo sin depender del repositorio original. No se trata de un modelo propio ni de un fine-tuning: la model card indica explicitamente que los archivos son copias exactas del original alojado en unsloth/Qwen3.5-4B-GGUF, con los mismos valores SHA256 y sin modificacion alguna.

El unico archivo distribuido es `Qwen3.5-4B-Q4_K_M.gguf` (2.740.937.888 bytes, aproximadamente 2,7 GB), una cuantizacion Q4_K_M generada con el metodo imatrix. Los metadatos del Hub registran 4.205.751.296 parametros de pesos completos, lo que corresponde a un modelo denso de aproximadamente 4,2 mil millones de parametros. La licencia declarada es Apache 2.0, heredada del modelo original.

Su relevancia es limitada desde el punto de vista tecnico: al ser un espejo sin cambios, cualquier evaluacion de capacidades, rendimiento o arquitectura debe remitirse al modelo original Qwen3.5 4B y a su repositorio GGUF de unsloth. Este repositorio resulta util unicamente como punto de descarga alternativo para la aplicacion BekAI o para entornos que requieran una URL estable con el archivo ya cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado; generado con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO. La model card del repositorio espejo no incluye ningun detalle tecnico del modelo: se limita a documentar que el archivo `Qwen3.5-4B-Q4_K_M.gguf` es una copia byte a byte del publicado en `unsloth/Qwen3.5-4B-GGUF` en el commit `e87f176479d0855a907a41277aca2f8ee7a09523`, con SHA256 `00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4`.

La unica innovacion tecnica documentada en este repositorio es el proceso de cuantizacion: el archivo GGUF emplea el esquema Q4_K_M con calibracion imatrix, una tecnica que ajusta los factores de cuantizacion por capa usando estadisticas de activacion para reducir la perdida de calidad respecto a una cuantizacion uniforme. Para conocer la arquitectura (atencion, capas, cabeceras, contexto nativo) y el regimen de entrenamiento del modelo base, es necesario consultar la documentacion oficial de Qwen3.5 4B, que no forma parte de la informacion disponible.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que el formato GGUF puede servirse mediante endpoints compatibles con la API de inferencia.
- Razonamiento, codigo, matematicas, vision, tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada; deben verificarse en la documentacion del modelo original Qwen3.5 4B.
- Modo de pensamiento (thinking): no disponible.
- Capacidades de audio o vision: no disponible.

## Casos de uso

- Descarga alternativa para BekAI: la aplicacion BekAI puede apuntar a este repositorio para obtener el archivo GGUF sin depender del repositorio original, gracias a que el SHA256 coincide con el de unsloth/Qwen3.5-4B-GGUF.
- Inferencia local en equipos de consumo: el archivo Q4_K_M de 2,7 GB cabe en GPUs con 6-8 GB de VRAM y permite ejecutar el modelo con llama.cpp, Ollama o LM Studio en portatiles y estaciones de trabajo modestas.
- Prototipado de asistentes conversacionales: el tag `conversational` y el tamano de 4,2 mil millones de parametros lo hacen adecuado para experimentar con chatbots multi-turno en local antes de pasar a modelos mayores.
- Integracion en pipelines con endpoints compatibles: el tag `endpoints_compatible` permite servirlo detras de una API compatible con OpenAI para pruebas de integracion en aplicaciones existentes.
- Verificacion de integridad en distribucion: el repositorio documenta el SHA256 del archivo, lo que permite a un equipo de infraestructura validar que la descarga no se ha corrompido ni alterado.
- Evaluacion comparativa de cuantizaciones: al disponer de un Q4_K_M con imatrix, se puede usar como referencia para medir la perdida de calidad frente a cuantizaciones superiores (Q5_K_M, Q8_0) del mismo modelo base.
- Uso educativo y de demostracion: el tamano reducido y el formato GGUF facilitan demostraciones en talleres y cursos sobre despliegue local de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 2,7 GB en disco; se recomienda un minimo de 4-6 GB de VRAM para cargar los pesos y la cache KV, dependiendo de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutar el modelo; tambien funciona en CPU con llama.cpp.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas de VRAM en cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores GGUF compatibles con endpoints; vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DepraAI/qwen35-4b (espejo) | 4,2 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Hub de Hugging Face (espejo) |
| unsloth/Qwen3.5-4B-GGUF (original) | 4,2 B | no disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Hub de Hugging Face |
| Qwen3.5 4B (pesos originales) | 4,2 B | no disponible | safetensors | Apache 2.0 | Hub de Hugging Face |

La comparativa se limita al propio modelo base y su distribucion original, ya que la informacion disponible no incluye datos de otros modelos de la misma categoria. La diferencia practica entre este repositorio y unsloth/Qwen3.5-4B-GGUF es que el espejo solo publica una cuantizacion (Q4_K_M), mientras que el original ofrece un conjunto mas amplio de cuantizaciones.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: no aporta mejoras, fine-tuning ni ajustes respecto al modelo original; cualquier limitacion del modelo base aplica integramente.
- Sin documentacion tecnica propia: la model card no describe arquitectura, contexto, idiomas ni capacidades, por lo que el integrador debe consultar la documentacion de Qwen3.5 4B.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 4,2 mil millones de parametros, es previsible una tasa de alucinacion mayor que en modelos de mayor tamano, aunque no hay datos que lo confirmen.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; el repositorio remite a la licencia original.
- Un solo archivo y una sola cuantizacion: no se ofrecen variantes Q5, Q6 u Q8, lo que limita la eleccion de compromiso calidad/tamano.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso ni de mantenimiento continuado.
- Fecha de creacion registrada en 2026-12-18: conviene verificar la vigencia y la correspondencia con el commit original antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DepraAI/qwen35-4b
- Repositorio original GGUF (unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Archivo original en el commit referenciado: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/blob/e87f176479d0855a907a41277aca2f8ee7a09523/Qwen3.5-4B-Q4_K_M.gguf
