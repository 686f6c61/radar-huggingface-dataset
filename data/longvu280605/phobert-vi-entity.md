# longvu280605/phobert-vi-entity

## Resumen

`longvu280605/phobert-vi-entity` es un modelo de reconocimiento de entidades nombradas (NER) en vietnamita obtenido mediante ajuste fino de `vinai/phobert-base`. Lo publica el usuario `longvu280605` en Hugging Face con el pipeline `token-classification`, y su propósito es extraer 27 tipos de entidades de textos en vietnamita, con especial énfasis en 10 categorías "core" (persona, organizacion, lugar, tiempo, cantidad, identificador, referencias documentales, terminos y conceptos).

El modelo emplea una cabeza lineal de clasificacion de 55 etiquetas en formato BIO sobre los subwords de PhoBERT, con una ventana de 256 tokens y solapamiento de 64. Se entreno con 804 fragmentos anotados por Claude Sonnet en 12 dominios y 1000 fragmentos de texto legal anotados por reglas, con semilla 1. Su relevancia es limitada: apenas registra 1 descarga y 0 likes, y el propio autor advierte que es de uso interno y no publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, base de PhoBERT-base) con cabeza lineal de token classification |
| Parametros totales | 134.449.975 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens por ventana, con solapamiento de 64 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | other (el modelo base `vinai/phobert-base` es MIT, pero la licencia del ajuste se declara como "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `vinai/phobert-base`, un encoder basado en RoBERTa preentrenado para vietnamita, y le anade una cabeza lineal de clasificacion de tokens con 55 etiquetas en esquema BIO (27 tipos de entidad x 2 etiquetas + O). El vocabulario y la tokenizacion son los de PhoBERT, por lo que el texto de entrada debe tokenizarse con `underthesea.word_tokenize(..., use_token_normalize=False)` y unir las silabas con guion bajo, reproduciendo el preprocesado usado durante el entrenamiento. La prediccion se lee en el primer subword de cada palabra.

El conjunto de entrenamiento consta de 804 fragmentos anotados automaticamente por Claude Sonnet en 12 dominios y 1000 fragmentos de texto legal anotados mediante reglas, con semilla 1. No se reporta el numero total de tokens de entrenamiento ni si hubo tecnicas de regularizacion, RLHF o DPO. Las 27 categorias se agrupan en 10 tipos core, 8 tipos de regimen universitario y 9 tipos de comercio electronico; el autor indica que los tipos de los dos ultimos grupos estan debilmente aprendidos y recomienda usar los core.

## Capacidades

- Extraccion de entidades nombradas en vietnamita en 27 tipos, con 10 categorias core recomendadas.
- Clasificacion a nivel de token en formato BIO, con lectura de etiquetas en el primer subword de cada palabra.
- Procesamiento por ventanas de 256 tokens con solapamiento de 64, adecuado para documentos largos troceados.
- Umbral de confianza configurable: el autor recomienda mantener entidades con probabilidad media >= 0,5, y >= 0,9 en dominios con "pack".
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de etiquetado, no generativo.
- No dispone de modo de pensamiento, vision, audio ni capacidades multilingues fuera del vietnamita.

## Casos de uso

- Extraccion de entidades en contratos y documentos legales vietnamitas: el modelo identifica partes, fechas, importes y referencias documentales en fragmentos de 256 tokens, utiles para indexar expedientes.
- Procesamiento de procedimientos administrativos: segun el autor, alcanza F1 0,924 en el dominio de procedimientos administrativos, por lo que puede usarse para poblar bases de datos de tramites con entidades estructuradas.
- Analisis de documentacion fiscal: con F1 0,794 en el dominio de impuestos, sirve para extraer identificadores fiscales, cantidades y fechas de facturas y declaraciones.
- Enriquecimiento de corpus para busqueda semantica: las entidades extraidas pueden alimentar indices y filtros estructurados en un pipeline de recuperacion documental en vietnamita.
- Anotacion asistida de datos: el modelo puede preetiquetar textos para revision humana, reduciendo el coste de construir conjuntos NER en nuevos dominios.
- Extraccion de entidades en comercio electronico: aunque los 9 tipos de comercio electronico estan debilmente aprendidos, pueden usarse como senal preliminar con umbral alto (>= 0,9) y revision manual.
- Clasificacion de referencias internas y documentales: los tipos `ThamChieuTaiLieu` y `ThamChieuNoiBo` permiten detectar citas a documentos en flujos de gestion documental.

## Benchmarks y rendimiento

Resultados reportados por el autor (F1 estricto, solo tipos core, modelo solo, umbral 0,5):

| Conjunto | F1 |
|---|---|
| 8 dominios sin pack, agregado (240 fragmentos) | 0,776 |
| Procedimientos administrativos | 0,924 |
| Impuestos | 0,794 |
| Salud | 0,673 |

El autor advierte que las etiquetas de referencia fueron generadas y revisadas por Claude, sin verificacion humana, por lo que las cifras pueden estar sobreestimadas. Sobre VietBioNER (anotado por humanos), la combinacion de reglas y modelo alcanza aproximadamente 0,69.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo de pesos (134,4 M de parametros), mas overhead de activaciones y tokenizador; en fp16 alrededor de 0,27 GB.
- Cabe en cualquier GPU consumer reciente (RTX 3060, RTX 4090) y tambien en CPU para lotes pequenos.
- GPU recomendadas para produccion: T4, L4, A10 o A100 si se procesan grandes volumenes en lote.
- Opciones de despliegue: `transformers` con `PhobertTokenizer` (no `AutoTokenizer`), servidor de inferencia compatible con el pipeline `token-classification` (el Hub marca `endpoints_compatible`); no se documenta soporte en llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `longvu280605/phobert-vi-entity` | 134,4 M | 256 tokens por ventana | NER vietnamita, 27 tipos | other | Hugging Face, 1 descarga |
| `vinai/phobert-base` | ~135 M | 256 tokens | Encoder base vietnamita (sin cabeza NER) | MIT | Hugging Face, ampliamente usado |
| `vinai/phobert-large` | ~370 M | 256 tokens | Encoder base vietnamita | MIT | Hugging Face |
| `VinAI/PhoBERT-base` (variantes NER) | ~135 M | 256 tokens | NER vietnamita | MIT | Hugging Face |

No se dispone de resultados de benchmarks comparativos publicados frente a otros modelos NER vietnamitas en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo es solo para uso interno y no publico, y que los datos de entrenamiento incluyen documentos con derechos de autor de empresas.
- Las etiquetas de entrenamiento fueron generadas por un LLM (Claude) sin verificacion humana, lo que introduce ruido y posible sesgo de anotacion.
- Los 8 tipos de regimen universitario y los 9 tipos de comercio electronico estan debilmente aprendidos; el autor recomienda limitarse a los 10 tipos core.
- La licencia se declara como "other" sin texto adicional, por lo que las condiciones de uso comercial no estan claras y deben consultarse con el autor.
- El modelo solo procesa vietnamita y requiere un preprocesado especifico (`underthesea.word_tokenize` con `use_token_normalize=False` y union con guion bajo); usar otro tokenizador o preprocesado degrada el rendimiento.
- La ventana de 256 tokens obliga a trocear documentos largos, con riesgo de entidades partidas en los limites.
- Riesgo de alucinacion de entidades en dominios fuera de los 12 dominios de entrenamiento; se recomienda umbral alto y revision humana.
- Solo registra 1 descarga y 0 likes, por lo que no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/longvu280605/phobert-vi-entity
- Modelo base: https://huggingface.co/vinai/phobert-base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
