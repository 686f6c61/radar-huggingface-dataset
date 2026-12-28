# l0c4lh0s7/Hindi-ner-v2

## Resumen

Hindi-ner-v2 es un modelo de reconocimiento de entidades nombradas (NER) especializado en transcripciones de voz en hindi, desarrollado por el usuario de Hugging Face l0c4lh0s7 como componente de datos del pipeline de su modelo Syrinx-3B. Se trata de un fine-tuning de `google/muril-base-cased` (237 M parametros) para clasificacion de tokens, disenado para detectar cinco tipos de entidad (`PER`, `LOC`, `ORG`, `NUMEX` y `TIMEX`) en texto devanagari con caracteristicas de salida de ASR: sin puntuacion, numeros escritos con palabras y presencia de disfluencias.

Su relevancia radica en el tratamiento especifico del dominio ASR. Una segunda etapa de entrenamiento reescribe los datos como si procedieran de un sistema de reconocimiento de voz, lo que permite mantener el rendimiento en F1 dentro de 0,02 puntos respecto al texto limpio, mientras que otros modelos como IndicNER caen hasta 0,10 puntos en ese mismo escenario. El modelo unifica los esquemas de etiquetado de HiNER, Naamapadam, IL-NER Hindi y MASSIVE hi-IN en un unico estandar.

Importante: el repositorio solo publica el codigo de entrenamiento y la model card. Los pesos NO estan publicados, por lo que los ejemplos de carga con `from_pretrained` requieren acceso privado autenticado (segun el aviso de la propia model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder (MuRIL base cased) fine-tuneado para clasificacion de tokens |
| Parametros totales | 237 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; se recomienda trocear en bloques de ~35 palabras y `max_length=256` en el ejemplo de codigo |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (hi), escritura devanagari |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | No disponible (los pesos no estan publicados en el repositorio; el repo ocupa 0,0 GB y solo contiene codigo y model card) |

## Arquitectura y entrenamiento

El modelo parte de `google/muril-base-cased`, un encoder tipo BERT de 237 M de parametros preentrenado para lenguas indicas, y lo ajusta mediante fine-tuning para etiquetado de secuencias (NER) en hindi. El esquema de etiquetas cubre cinco categorias: personas (`PER`), localizaciones (`LOC`), organizaciones (`ORG`), expresiones numericas (`NUMEX`) y expresiones temporales (`TIMEX`). El contenido de la model card muestra que se unificaron los esquemas de etiquetado de cuatro corpus (HiNER, Naamapadam, IL-NER Hindi y MASSIVE hi-IN) en un estandar comun antes del entrenamiento.

La innovacion tecnica principal es la segunda etapa de entrenamiento sobre datos reescritos en estilo ASR: se elimino la puntuacion, se convirtieron las cifras a palabras y se simularon muletillas y errores ortograficos tipicos de transcripcion automatica. La model card indica que este ajuste mejora entre 12 y 19 puntos de F1 respecto a un codificador MuRIL congelado con cabeza lineal y que mantiene la precision en texto tipo transcripcion. El codigo de entrenamiento esta en la carpeta `code/` del repositorio. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO (no disponible).

## Capacidades

- Reconocimiento de entidades nombradas en hindi (devanagari) con cinco tipos: `PER`, `LOC`, `ORG`, `NUMEX`, `TIMEX`.
- Funcionamiento robusto sobre texto de estilo ASR: sin puntuacion, numeros escritos en palabras, disfluencias y errores ortograficos simulados.
- Clasificacion a nivel de palabra: cada palabra recibe la etiqueta de su primer sub-token.
- Procesamiento de textos por trozos (se recomiendan bloques de ~35 palabras) para entradas largas.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni vision (es un encoder de clasificacion).
- Cobertura multilingue limitada al hindi en escritura devanagari.

## Casos de uso

- **Transcripcion y analisis de llamadas de atencion al cliente en hindi**: el modelo extrae nombres de personas, empresas, localizaciones y fechas directamente de las transcripciones ASR, evitando tener que limpiar la puntuacion o normalizar numeros antes del proceso.
- **Sistemas de comandos de voz (voice assistants)**: al estar evaluado sobre MASSIVE hi-IN (comandos hablados, F1 0,8139), es adecuado para extraer entidades de comandos dictados, como lugares o cantidades, en un asistente de voz en hindi.
- **Extraccion de entidades en documentos legales o administrativos digitalizados por OCR/ASR**: funciona con tolerancia a errores tipicos de transcripcion (disfluencias, numeros en palabras), util cuando la fuente original no es texto limpio.
- **Enriquecimiento de corpus para entrenamiento de LLMs**: su uso original es el pipeline de datos de Syrinx-3B, donde sirve para etiquetar entidades en grandes volumenes de transcripciones hindi antes de la fase de entrenamiento.
- **Anonimizacion o redaccion de datos personales en logs de voz**: dado que detecta `PER` (personas) con F1 de 0,85-0,87 en transcripciones reales (matching relajado), puede usarse como primer filtro para localizar menciones a personas y sustituirlas antes de almacenar los logs.
- **Analisis de noticias y medios en hindi con errores de fuente**: en datos no vistos como MultiCoNER II Hindi obtiene F1 0,707, superior a IndicNER (0,629), lo que lo hace util en tareas de extraccion sobre entradas ruidosas fuera del dominio de entrenamiento.
- **Normalizacion de esquemas NER en pipelines existentes**: al unificar cuatro esquemas publicos en un unico conjunto de etiquetas, simplifica la migracion de sistemas que hoy usan HiNER, Naamapadam, IL-NER o MASSIVE por separado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros; `verified: false` en el model-index):

| Conjunto de test | F1 estricto | Precision | Recall |
|---|---|---|---|
| HiNER test (no plantillado), estilo ASR | 0,8621 | 0,8533 | 0,8711 |
| IL-NER Hindi test, estilo ASR | 0,8020 | 0,7971 | 0,8070 |
| Naamapadam Hindi test, estilo ASR | 0,8223 | 0,8145 | 0,8301 |
| MASSIVE hi-IN test (comandos hablados) | 0,8139 | 0,7869 | 0,8428 |
| MultiCoNER II Hindi test (no visto) | 0,7071 | 0,6673 | 0,7520 |
| WikiANN Hindi test (no visto) | 0,6516 | 0,6333 | 0,6710 |

Datos adicionales de la model card:
- En transcripciones reales del Final-Dataset, `PER`, `LOC` y `TIMEX` alcanzan F1 de 0,85 a 0,87 con matching relajado.
- Sobre MultiCoNER II Hindi, el autor reporta F1 de 0,707 frente a 0,629 de IndicNER.
- La caida de F1 en texto tipo transcripcion respecto a texto limpio es de hasta 0,02 puntos, mientras que en IndicNER llega a 0,10.

## Requisitos de hardware

- **VRAM estimada**: al tratarse de un encoder BERT base de 237 M de parametros, la inferencia en FP32 ocupa aproximadamente 0,9-1,0 GB de VRAM y en FP16/bf16 alrededor de 0,5 GB (estimacion segun el tamano del modelo; el autor no publica cifras).
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en RTX 4090, RTX 3060 y similares, y tambien en GPU de datacenter como A100 o H100, aunque no las necesita.
- **Consumer GPU**: si, cabe comodamente en cualquier GPU consumer moderna e incluso en CPU para lotes pequenos.
- **Opciones de despliegue**: `transformers` con `AutoModelForTokenClassification`; tambien compatible con endpoints (tag `endpoints_compatible`). No se documentan soporte en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.
- **Restriccion importante**: los pesos no estan publicados; la carga requiere acceso privado autenticado (`huggingface-cli login`, segun la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Hindi-ner-v2 (este modelo) | 237 M | No disponible | F1 0,862 en HiNER ASR; 0,707 en MultiCoNER II | CC-BY-SA-4.0 | No publicados (solo codigo y model card) |
| IndicNER | No disponible | No disponible | F1 0,629 en MultiCoNER II; cae hasta 0,10 en texto ASR (segun la model card) | No disponible | No disponible |
| MuRIL base congelado + cabeza lineal | 237 M | No disponible | 12-19 puntos de F1 por debajo de este modelo (segun la model card) | No disponible | `google/muril-base-cased` accesible en Hugging Face |

## Limitaciones y advertencias

- **Pesos no publicados**: el repositorio solo contiene codigo y model card; el propio autor advierte de que los ejemplos que cargan `l0c4lh0s7/Hindi-ner-v2` no funcionan sin acceso privado a los pesos. No es desplegable tal cual.
- **Ambito limitado al hindi en devanagari**: no hay soporte documentado para otros idiomas ni para texto en transliteracion romana.
- **Riesgo de alucinacion de entidades**: como todo modelo de NER, puede asignar etiquetas a tokens que no son entidades, especialmente en entradas fuera del dominio (WikiANN Hindi, F1 0,6516, es un ejemplo de caida en datos no vistos).
- **Sesgos**: la model card menciona que se realizaron "bias probes", pero no se publican los resultados ni se detallan los sesgos detectados.
- **Rendimiento dependiente del estilo de entrada**: el modelo esta optimizado para texto tipo transcripcion; se recomienda eliminar puntuacion y trocear en bloques de ~35 palabras antes de inferir.
- **Licencia CC-BY-SA-4.0**: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia (share-alike); conviene revisar la compatibilidad con el producto final.
- **Resultados no verificados**: todos los valores de benchmark del model-index tienen `verified: false`; deberian revalidarse antes de tomarlos como cifras de referencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/l0c4lh0s7/Hindi-ner-v2
- Modelo base: https://huggingface.co/google/muril-base-cased
- Proyecto relacionado (Syrinx-3B): https://huggingface.co/l0c4lh0s7/syrinx-3B
- Dataset HiNER: cfilt/HiNER-original (en Hugging Face)
- Dataset Naamapadam: ai4bharat/naamapadam (en Hugging Face)
- Dataset NER: Sankalp-Bahad/NER-Dataset (en Hugging Face)
- Dataset MASSIVE: AmazonScience/massive (en Hugging Face)
- Dataset MultiCoNER II: MultiCoNER/multiconer_v2 (en Hugging Face)
- Dataset WikiANN: unimelb-nlp/wikiann (en Hugging Face)
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
