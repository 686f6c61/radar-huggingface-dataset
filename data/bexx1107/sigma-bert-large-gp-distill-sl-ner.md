# Bexx1107/SIGMA-BERT-large-GP-Distill-sl-ner

## Resumen

SIGMA-BERT-large-GP-Distill-sl-ner es un modelo de reconocimiento de entidades nombradas (NER) para esloveno, publicado por el usuario Bexx1107 y construido sobre el backbone LHRS-UM-FERI/SIGMA-BERT-large, de arquitectura ModernBERT. Con 395 millones de parametros (aproximadamente 0,40B), resuelve la extraccion de entidades en cinco categorias estandar del esquema SloBench/SUK: PER, DERIV-PER, LOC, ORG y MISC.

Su principal aportacion tecnica es la destilacion de conocimiento desde un profesor de 12B (cjvt/GaMS3-12B con la tecnica Just Pass Twice y una cabeza GlobalPointer), logrando un estudiante 30 veces mas pequeno que iguala o supera al profesor en el conjunto de validacion SENTICOREF-VAL. Emplea una supervision dual: etiquetado IOB2 a nivel de subpalabra y una cabeza GlobalPointer con RoPE (head_dim=64) para la deteccion de spans, combinadas mediante una funcion de perdida dual.

El modelo es relevante porque demuestra que un encoder compacto especializado puede competir con sistemas mucho mayores en NER esloveno: en la evaluacion oficial de SloBench obtiene un F1 de 98,00, con la mejor precision global (98,31) y el mejor F1 en ORG (97,59) entre los sistemas enviados. Su licencia CC-BY-SA-4.0 y su tamano lo hacen viable en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza dual IOB2 + GlobalPointer con RoPE (head_dim=64) |
| Parametros totales | 395.070.000 (0,40B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de entrenamiento de 512 subpalabras empaquetadas por documento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, entrenamiento con pesos maestros float32 y autocast bf16) |
| Idiomas soportados | Esloveno (sl) |
| Licencia | CC-BY-SA-4.0 (pesos); codigo de inferencia Apache-2.0/MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de LHRS-UM-FERI/SIGMA-BERT-large, un encoder ModernBERT de 395,07 millones de parametros, y le anade dos cabezas de clasificacion: una cabeza secuencial IOB2 a nivel de cada subpalabra y una cabeza GlobalPointer basada en RoPE con dimension de cabeza 64, que modela la deteccion de spans directamente. La perdida de entrenamiento combina entropia cruzada sobre las etiquetas IOB2 y un termino ponderado (0,15) de CircleLoss de la GlobalPointer. El entrenamiento usa AdamW con betas (0,9, 0,98), epsilon 1e-6, learning rate de 3e-5 para el backbone y 3e-4 para las cabezas, batch efectivo de 32, ventanas de 512 subpalabras empaquetadas por documento y pesos maestros en float32 con autocast bf16 sobre GPU L4. Los checkpoints finales se obtienen promediando las epocas 4 y 5 mediante Stochastic Weight Averaging.

La destilacion proviene de un profesor cjvt/GaMS3-12B con la tecnica Just Pass Twice y una cabeza GlobalPointer (F1 de 97,7237 en SENTICOREF-VAL). Los datos de entrenamiento combinan corpus dorados sin solapamiento con el test (SUK 1.1: senticoref, ssj500k-syn y elexiswsd, excluyendo senticoref1581 y senticoref908; ademas de Janes-Tag 3.0) y 3.835 parrafos de Wikipedia eslovena anotados por el profesor y filtrados por acuerdo entre las cabezas GP y CRF, con 8.496 spans PER, 12.328 LOC, 4.780 ORG, 3.486 MISC y 481 DERIV-PER. El resultado es un estudiante de 0,40B que iguala al profesor de 12B en validacion (97,7423 frente a 97,7237).

## Capacidades

- Reconocimiento de entidades nombradas en esloveno en cinco categorias: PER, DERIV-PER, LOC, ORG y MISC.
- Clasificacion de tokens (pipeline token-classification) con etiquetado BIO2 a nivel de subpalabra.
- Deteccion de spans mediante GlobalPointer con umbral configurable (por defecto th=-0,3), util para ajustar precision frente a recall.
- Extraccion de entidades derivadas de persona (DERIV-PER), como adjetivos posesivos derivados de nombres propios (por ejemplo, Janseva).
- Procesamiento de documentos con ventanas de 512 subpalabras empaquetadas, sin truncado agresivo en textos largos.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni modo de pensamiento: es un modelo exclusivamente discriminativo para NER.

## Casos de uso

- Anonimizacion y pseudonimizacion de documentos legales y administrativos eslovenos: el modelo identifica personas, organizaciones y lugares con precision del 98,31, lo que permite sustituir entidades por marcadores en flujos de cumplimiento de RGPD.
- Extraccion de entidades en noticias y archivos periodisticos eslovenos: la ventana de 512 subpalabras empaquetadas por documento permite procesar articulos completos y alimentar indices de busqueda o bases de conocimiento.
- Enriquecimiento de corpus linguisticos y anotacion asistida: investigadores pueden preanotar corpus con F1 de 98,00 y revisar manualmente solo los casos dudosos, reduciendo el coste de anotacion.
- Procesamiento de documentos historicos y administrativos en flujos de digitalizacion: la deteccion de DERIV-PER (F1 de 96,84) cubre formas derivadas frecuentes en textos eslovenos que los modelos genericos suelen omitir.
- Integracion en pipelines de extraccion de informacion para banca, seguros o administracion publica: el modelo cabe en GPU de consumo y puede desplegarse como servicio de inferencia en CPU o GPU para procesar lotes de documentos.
- Analisis de redes de entidades y grafos de conocimiento: los spans de ORG y LOC (F1 de 97,59 y 98,51 respectivamente) permiten construir relaciones entre organizaciones y ubicaciones a partir de grandes volumenes de texto.
- Moderacion y verificacion de contenido: la alta precision global (98,31) reduce falsos positivos al marcar entidades en contenidos generados por usuarios.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---:|
| F1 (SloBench NER, test oculto, 81 documentos) | 98,0000 |
| Precision | 98,3051 |
| Recall | 97,6968 |
| F1 (PER) | 99,1453 |
| F1 (DERIV-PER) | 96,8421 |
| F1 (LOC) | 98,5057 |
| F1 (ORG) | 97,5948 |
| F1 (MISC) | 81,7391 |

Comparativa en el leaderboard oficial de SloBench NER (81 documentos de test, 43.674 tokens):

| Modelo | Parametros | F1 | Precision | Recall | PER | DERIV-PER | LOC | ORG | MISC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Leaderboard #1 (rudar-gliner2) | ~0,30B | 98,1475 | 97,9459 | 98,3499 | 99,5449 | 98,9691 | 99,0453 | 97,0696 | 83,4783 |
| SIGMA-BERT-large-GP-Distill-0.4B (este modelo) | 0,40B | 98,0000 | 98,3051 | 97,6968 | 99,1453 | 96,8421 | 98,5057 | 97,5948 | 81,7391 |
| SIGMA-BERT-large-ner (UM FERI) | 0,40B | 97,9935 | 97,7755 | 98,2124 | 99,3182 | 97,9592 | 99,1055 | 97,1034 | 79,3388 |

Validacion interna en SENTICOREF-VAL (75 documentos, 90% split):

| Modelo / cabeza | SC_F1 | Precision | Recall | PER | DERIV-PER | LOC | ORG | MISC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Profesor: GaMS3-12B-JPT + GP | 97,7237 | 98,25 | 97,20 | 99,34 | 94,25 | 98,13 | 97,39 | 87,70 |
| Estudiante 0,40B: cabeza IOB2 | 97,2280 | 97,46 | 96,99 | 99,08 | 95,45 | 98,57 | 97,06 | 75,00 |
| Estudiante 0,40B: GlobalPointer (th=-0,3) | 97,7423 | 98,22 | 97,27 | 99,34 | 96,63 | 98,57 | 97,44 | 82,87 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en float32 (tamano del repo), alrededor de 0,8 GB en bf16 y menos de 0,5 GB en cuantizacion de 8 bits. No se han publicado medidas oficiales de VRAM.
- GPU recomendadas: el autor entreno sobre NVIDIA L4; para inferencia son suficientes GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, e incluso CPU para lotes pequenos.
- Cabe en GPU de consumo: si, con amplio margen, dado que el modelo ronda los 0,4B de parametros.
- Opciones de despliegue: el repositorio incluye modeling_sigma_gp.py con las funciones load_sigma_gp_ner y predict_tokens; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Al ser un encoder de clasificacion de tokens, el despliegue habitual seria un servidor de inferencia propio o un pipeline de token-classification de Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 SloBench NER | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SIGMA-BERT-large-GP-Distill-sl-ner (este modelo) | 0,40B | No disponible (ventanas de 512 subpalabras) | 98,0000 | CC-BY-SA-4.0 | Hugging Face |
| rudar-gliner2 | ~0,30B | No disponible | 98,1475 | No disponible | SloBench leaderboard |
| SIGMA-BERT-large-ner (UM FERI) | 0,40B | No disponible | 97,9935 | No disponible | Hugging Face / SloBench leaderboard |
| GaMS3-12B-JPT + GP (profesor) | 12B | No disponible | No evaluado en SloBench en la informacion disponible (97,7237 en SENTICOREF-VAL) | Gemma Terms of Use | Hugging Face |

## Limitaciones y advertencias

- El modelo solo soporta esloveno; no esta entrenado para otros idiomas.
- La categoria MISC es claramente la mas debil (F1 de 81,74 en test y 82,87 en validacion), muy por debajo del resto de categorias.
- Los resultados de benchmark son declarados por el autor y no estan verificados (verified: false en el model-index).
- La licencia CC-BY-SA-4.0 obliga a compartir obras derivadas bajo la misma licencia y exige atribucion; puede ser restrictiva para uso comercial propietario.
- El codigo de inferencia requiere el archivo modeling_sigma_gp.py del repositorio; no es un pipeline estandar de Transformers sin codigo personalizado.
- El umbral de la cabeza GlobalPointer (th=-0,3) afecta al equilibrio precision/recall y debe ajustarse por caso de uso.
- Riesgo de alucinacion no aplica en sentido generativo, pero si puede haber errores de clasificacion en entidades ambiguas o poco frecuentes.
- El modelo se construyo con datos de Wikipedia anotados por un profesor de 12B; los sesgos de ese profesor pueden propagarse al estudiante.
- No se dispone de informacion sobre sesgos demograficos o geograficos especificos.

## Enlaces

- Hugging Face: https://huggingface.co/Bexx1107/SIGMA-BERT-large-GP-Distill-sl-ner
- Modelo base: https://huggingface.co/LHRS-UM-FERI/SIGMA-BERT-large
- Profesor de destilacion: https://huggingface.co/cjvt/GaMS3-12B
- Leaderboard SloBench NER: https://slobench.cjvt.si/leaderboard/view/12
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
