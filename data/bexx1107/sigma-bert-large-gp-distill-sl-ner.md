# Bexx1107/SIGMA-BERT-large-GP-Distill-sl-ner

## Resumen

SIGMA-BERT-large-GP-Distill-sl-ner es un modelo de reconocimiento de entidades nombradas (NER) para esloveno, desarrollado por el usuario Bexx1107 sobre el backbone LHRS-UM-FERI/SIGMA-BERT-large (arquitectura ModernBERT) de la Universidad de Maribor (UM FERI). Con 395,07 millones de parametros (0,40B), resuelve la extraccion de entidades en texto esloveno mediante una cabeza dual que combina etiquetado IOB2 a nivel de subword y un GlobalPointer con RoPE (head_dim=64) para supervision de spans.

Su relevancia radica en la destilacion de conocimiento desde un profesor de 12B (cjvt/GaMS3-12B con Just Pass Twice y GlobalPointer) hacia un estudiante de 0,40B: el estudiante iguala al profesor en validacion (F1 de 97,7423 frente a 97,7237 en SENTICOREF-VAL) con 30 veces menos parametros. En el benchmark oficial SloBench NER obtiene un F1 de 98,0000, con la mejor precision global (98,3051) y el mejor F1 en la categoria ORG (97,5948) entre los sistemas enviados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (backbone SIGMA-BERT-large) con cabeza dual IOB2 + GlobalPointer con RoPE |
| Parametros totales | 395,07M (0,40B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de entrenamiento de 512 subwords con document packing) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Esloveno (sl) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de SIGMA-BERT-large (395,07M parametros) y anade dos cabezas de clasificacion: una de etiquetado IOB2 a nivel de cada subword y otra GlobalPointer con RoPE (head_dim=64) que puntua spans directamente. La perdida combinada es CE_every_subword + 0,15 * GlobalPointer_CircleLoss. El entrenamiento uso pesos maestros en float32 con autocast bf16 en GPU L4, optimizador AdamW (betas=(0,9, 0,98), eps=1e-6), learning rate de 3e-5 para el backbone y 3e-4 para las cabezas, batch efectivo de 32 y ventanas de 512 subwords con document packing. Los checkpoints finales se obtuvieron mediante Stochastic Weight Averaging de las epocas 4 y 5.

Los datos de entrenamiento combinan oro limpio y plata destilada, sin solapamiento con test ni validacion. El oro procede de SUK 1.1 (senticoref, ssj500k-syn, elexiswsd, excluyendo senticoref1581 y senticoref908 por solapamiento con test) y Janes-Tag 3.0. Los datos plateados son 3.835 parrafos de Wikipedia eslovena (wikimedia/wikipedia 20231101.sl) anotados por el profesor GaMS3-12B con Just Pass Twice + GlobalPointer y filtrados por acuerdo GP + CRF, aportando 8.496 spans PER, 12.328 LOC, 4.780 ORG, 3.486 MISC y 481 DERIV-PER.

## Capacidades

- Reconocimiento de entidades nombradas en esloveno en cinco categorias: PER, DERIV-PER, LOC, ORG y MISC.
- Etiquetado BIO2 a nivel de token y extraccion de spans mediante GlobalPointer con umbral configurable (gp_thresh, por defecto -0,3).
- Deteccion de adjetivos y nombres derivados de persona (DERIV-PER, como "Janseva").
- Clasificacion de secuencias (pipeline token-classification).
- Inferencia en CPU o GPU con codigo de modelado propio (modeling_sigma_gp.py).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Extraccion de entidades en corpus legales y administrativos eslovenos: el modelo puede procesar documentos de SUK o Janes-Tag para poblar bases de datos de personas, organizaciones y localizaciones con F1 superior al 97% en validacion.
- Enriquecimiento de articulos de Wikipedia eslovena: dado su entrenamiento con parrafos de Wikipedia, es adecuado para anotar automaticamente entidades en nuevos articulos y alimentar grafos de conocimiento.
- Indexacion y busqueda semantica de noticias: la deteccion de PER, ORG y LOC permite construir indices facetados para buscadores de medios en esloveno.
- Analisis de documentos financieros y de registro mercantil: la alta precision en ORG (97,5948 en SloBench) lo hace util para extraer nombres de empresas de registros y contratos.
- Anonimizacion y pseudonimizacion de textos: la deteccion de PER y DERIV-PER permite localizar referencias a personas antes de publicar o compartir documentos.
- Procesamiento por lotes en pipelines de NLP: al ser un modelo de 0,40B con formato safetensors, puede desplegarse en servidores modestos para anotar grandes volumenes de texto esloveno sin depender de LLM de gran tamano.
- Investigacion en destilacion de conocimiento: sirve como caso de estudio reproducible de como un estudiante de 0,40B iguala a un profesor de 12B en NER.

## Benchmarks y rendimiento

Validacion retenida SENTICOREF-VAL (75 documentos, split 90%):

| Modelo / Cabeza | SC_F1 | Precision | Recall | PER | DERIV-PER | LOC | ORG | MISC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Profesor: GaMS3-12B-JPT + GP | 97,7237 | 98,25 | 97,20 | 99,34 | 94,25 | 98,13 | 97,39 | 87,70 |
| Estudiante 0,40B: cabeza IOB2 | 97,2280 | 97,46 | 96,99 | 99,08 | 95,45 | 98,57 | 97,06 | 75,00 |
| Estudiante 0,40B: GlobalPointer (th=-0,3) | 97,7423 | 98,22 | 97,27 | 99,34 | 96,63 | 98,57 | 97,44 | 82,87 |

SloBench NER test oficial (81 documentos, 43.674 tokens):

| Modelo | Parametros | F1 | Precision | Recall | PER | DERIV-PER | LOC | ORG | MISC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Leaderboard #1 (rudar-gliner2) | ~0,30B | 98,1475 | 97,9459 | 98,3499 | 99,5449 | 98,9691 | 99,0453 | 97,0696 | 83,4783 |
| SIGMA-BERT-large-GP-Distill-0.4B (este modelo) | 0,40B | 98,0000 | 98,3051 | 97,6968 | 99,1453 | 96,8421 | 98,5057 | 97,5948 | 81,7391 |
| SIGMA-BERT-large-ner (UM FERI) | 0,40B | 97,9935 | 97,7755 | 98,2124 | 99,3182 | 97,9592 | 99,1055 | 97,1034 | 79,3388 |

Destaca como numero 1 en precision global (98,3051) y en F1 de ORG (97,5948) entre los sistemas enviados.

## Requisitos de hardware

- VRAM estimada para inferencia: no se han publicado cifras oficiales; con 395M parametros en fp32 serian aproximadamente 1,6 GB de pesos, y en bf16 alrededor de 0,8 GB, mas el overhead de activaciones para secuencias de 512 tokens.
- GPU recomendadas: el entrenamiento se realizo en GPU L4; para inferencia son suficientes GPU consumer como RTX 3090, RTX 4090 o incluso GPU de gama media con 4-8 GB de VRAM.
- Cabe en GPU consumer: si, con margen amplio en cualquier GPU con al menos 2-4 GB de VRAM en bf16.
- Opciones de despliegue: inferencia mediante el codigo propio modeling_sigma_gp.py incluido en el repositorio; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 SloBench | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SIGMA-BERT-large-GP-Distill-sl-ner | 0,40B | No disponible | 98,0000 | CC-BY-SA-4.0 | Hugging Face |
| rudar-gliner2 | ~0,30B | No disponible | 98,1475 | No disponible | Leaderboard SloBench |
| SIGMA-BERT-large-ner (UM FERI) | 0,40B | No disponible | 97,9935 | CC-BY-SA-4.0 | Hugging Face |
| GaMS3-12B-JPT + GP (profesor) | 12B | No disponible | No disponible en SloBench | Gemma Terms of Use | Hugging Face |

El modelo compite directamente con rudar-gliner2 y con el NER de UM FERI en el leaderboard de SloBench, con resultados muy cercanos (diferencia de 0,15 puntos de F1 respecto al primero) y ventaja en precision y ORG.

## Limitaciones y advertencias

- Solo soporta esloveno; no es multilingue.
- La categoria MISC presenta el rendimiento mas bajo (81,7391 en SloBench), sensiblemente inferior al resto de categorias.
- Riesgo de alucinacion de spans en entidades ambiguas o de frontera difusa, especialmente en MISC y DERIV-PER.
- La licencia CC-BY-SA-4.0 obliga a compartir derivados bajo la misma licencia y a atribuir, lo que puede ser restrictivo para uso comercial propietario.
- Los datos plateados proceden de anotacion automatica con GaMS3-12B (Gemma Terms of Use), lo que anade condiciones de uso del profesor.
- No se documenta longitud maxima de contexto; las ventanas de entrenamiento fueron de 512 subwords, por lo que textos mas largos requieren troceado.
- Requiere el codigo de modelado personalizado modeling_sigma_gp.py; no es un pipeline estandar de transformers sin ese archivo.
- El umbral de GlobalPointer (gp_thresh=-0,3) esta ajustado a la validacion; valores distintos pueden alterar precision y recall.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que su validacion externa es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Bexx1107/SIGMA-BERT-large-GP-Distill-sl-ner
- Modelo base: https://huggingface.co/LHRS-UM-FERI/SIGMA-BERT-large
- Profesor de destilacion: https://huggingface.co/cjvt/GaMS3-12B
- Leaderboard SloBench NER: https://slobench.cjvt.si/leaderboard/view/12
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
