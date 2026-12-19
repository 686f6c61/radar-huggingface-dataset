# AntoniusJeffri/indonesian-multimodal-hoax-detection

## Resumen

`indonesian-multimodal-hoax-detection` es un conjunto de cabezas de clasificación (no un modelo completo) para detectar bulos políticos en indonesio a partir de pares imagen-texto compuestos por titular, cuerpo, texto OCR e imagen. Lo desarrolla el usuario AntoniusJeffri y se apoya en codificadores públicos congelados: IndoBERT (`indobenchmark/indobert-base-p1`), ResNet-18 o EfficientNet-B0 con pesos de ImageNet, y una característica de similitud coseno extraída de CLIP. El repositorio contiene únicamente los pesos de las cabezas (entre 0,3 y 7 MB por checkpoint), no los codificadores base.

La propuesta es relevante porque aborda la desinformación multimodal en un idioma con menos recursos como el indonesio, combinando señales textuales (titular, cuerpo y OCR) con señales visuales. El checkpoint principal (IndoBERT + ResNet-18 + CLIP) alcanza un macro-F1 agrupado de 0,974 en el conjunto de test (421 pares) y 0,962 en un conjunto de despliegue auditado de 241 pares. No obstante, el propio autor advierte de una caída notable en eventos no vistos (macro-F1 aproximado de 0,82) y de que el modelo depende mayoritariamente del texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión multimodal de cabezas de clasificación sobre codificadores congelados: IndoBERT (texto), ResNet-18 o EfficientNet-B0 (imagen) y característica coseno de CLIP |
| Parametros totales | No disponible (las cabezas pesan entre 0,3 y 7 MB; los codificadores base no se incluyen en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (id) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (`best.pt`), cargables con `torch.load(..., weights_only=True)`; metadatos en `contract.json`, `vocabulary.json` y `test_predictions.csv` |

## Arquitectura y entrenamiento

El sistema es un clasificador binario multimodal que combina tres ramas: una rama textual basada en IndoBERT (`indobenchmark/indobert-base-p1`, revisión `c2cd0b5`) que procesa titular, cuerpo y texto OCR; una rama visual basada en ResNet-18 o EfficientNet-B0 con pesos de ImageNet; y una característica escalar de similitud coseno entre imagen y texto obtenida con CLIP. Las cabezas de fusión (`Fusion`, `Unimodal`, `Bilstm`) están implementadas en `app/app.py` del repositorio de GitHub. También se publican variantes unimodales (solo texto con BiLSTM o IndoBERT; solo imagen con ResNet-18 o EfficientNet-B0) y variantes con distinto conjunto de entradas (titular+cuerpo+OCR frente a titular+OCR).

El entrenamiento se realizó sobre pares imagen-texto de contenido político indonesio con etiquetas `hoax=0, real=1` y umbral de decisión 0,5. El conjunto de test tiene 421 pares con partición agrupada (near-duplicates, eventos compartidos, imágenes y afirmaciones nunca cruzan entre particiones) y el conjunto de despliegue tiene 241 pares auditados recopilados por separado. La selección de modelos se hizo únicamente con macro-F1 de validación. Las estadísticas de normalización de la característica CLIP y los pesos de clase (`train_only_statistics.json`) se calcularon solo sobre la partición de entrenamiento. No se detalla el número de tokens de entrenamiento ni si hubo ajuste fino con RLHF/DPO (no aplica a un clasificador).

## Capacidades

- Clasificación binaria de pares imagen-texto en indonesio: bulo (`hoax`) frente a contenido real.
- Procesamiento conjunto de titular, cuerpo, texto OCR extraído de la imagen e imagen.
- Variantes unimodales: clasificación solo con texto (BiLSTM o IndoBERT) y solo con imagen (ResNet-18 o EfficientNet-B0).
- Variantes con subconjuntos de entrada: titular+cuerpo+OCR y titular+OCR.
- Integración con codificadores públicos congelados, lo que reduce el coste de entrenamiento y facilita la reproducibilidad (revisiones y hashes SHA-256 fijados en `contract.json`).
- No dispone de tool calling, modo de razonamiento explícito, capacidades de agente ni generación de texto.

## Casos de uso

- Triaje previo para verificadores humanos: el modelo clasifica pares imagen-texto de contenido político indonesio y prioriza los casos marcados como bulo para revisión manual, aprovechando el macro-F1 de 0,962 en el conjunto de despliegue auditado.
- Monitorización de redes sociales y grupos de mensajería: se puede ejecutar sobre publicaciones con imagen y texto para señalar posibles bulos antes de que un verificador los examine.
- Detección de desinformación basada en capturas de pantalla: la rama OCR permite procesar imágenes con texto incrustado (titulares falsos, capturas de tuit) y combinarlo con el titular y el cuerpo.
- Análisis de campañas políticas: al clasificar lotes de publicaciones de un periodo concreto, permite estudiar la prevalencia de bulos por evento o fuente, siempre con supervisión humana.
- Filtrado previo en pipelines de moderación de contenido: puede actuar como primera etapa de bajo coste (las cabezas pesan menos de 7 MB) antes de modelos más caros o de revisión humana.
- Investigación académica en PLN multimodal para indonesio: las variantes unimodales y multimodales publicadas permiten comparar la contribución de texto, imagen y OCR en la detección de bulos.
- Evaluación de robustez ante eventos nuevos: el hold-out por evento (macro-F1 aproximado de 0,82) sirve como referencia para medir la generalización de sistemas de detección de desinformación.

## Benchmarks y rendimiento

Resultados publicados en la model card (macro-F1 agrupado en test de 421 pares y en conjunto de despliegue de 241 pares):

| Modelo | Entrada | Macro-F1 test | Macro-F1 despliegue |
|---|---|---|---|
| IndoBERT + ResNet-18 + CLIP (final) | titular + cuerpo + OCR | 0,974 | 0,962 |
| IndoBERT + EfficientNet-B0 + CLIP | titular + cuerpo + OCR | 0,971 | 0,970 |
| BiLSTM + ResNet-18 + CLIP | titular + cuerpo + OCR | 0,936 | 0,911 |
| Variantes con titular + OCR (tres diseños) | titular + OCR | 0,916 / 0,928 / 0,947 | 0,849 / 0,920 / 0,936 |
| BiLSTM solo texto (U-T1) | titular + cuerpo + OCR | 0,926 | 0,895 |
| IndoBERT solo texto (U-T2) | titular + cuerpo + OCR | 0,959 | 0,958 |
| ResNet-18 solo imagen (U-I1) | imagen | 0,856 | 0,922 |
| EfficientNet-B0 solo imagen (U-I2) | imagen | 0,863 | 0,886 |

En el hold-out por eventos no vistos, la model card indica una caída a macro-F1 aproximado de 0,82 y recall de bulos aproximado de 0,79. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; las cabezas ocupan entre 0,3 y 7 MB, pero hay que cargar IndoBERT base (aproximadamente 110 millones de parámetros), una CNN ResNet-18 o EfficientNet-B0 y el codificador CLIP para extraer la característica de similitud.
- GPU recomendadas: no disponible; por el tamaño de los codificadores, una GPU de consumo con 6-8 GB de VRAM debería ser suficiente, pero el autor no publica mediciones.
- Cabe en GPU de consumo: previsiblemente sí (codificadores de tamaño base), aunque no hay datos confirmados.
- Opciones de despliegue: PyTorch con `torch.load(path, map_location="cpu", weights_only=True)` y el código de inferencia de `app/app.py`; la demo pública usa Streamlit. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia interna, la propia model card compara las variantes del mismo proyecto: el modelo final multimodal (0,974 en test) supera a IndoBERT solo texto (0,959), a BiLSTM solo texto (0,926) y a los modelos solo imagen (0,856 y 0,863), lo que sugiere una contribución moderada de la rama visual sobre la textual.

## Limitaciones y advertencias

- El rendimiento cae en eventos no vistos: macro-F1 aproximado de 0,82 y recall de bulos aproximado de 0,79 en el hold-out por evento.
- Las etiquetas siguen la fuente de recopilación y los sellos de verificación de hechos dentro de las imágenes no se eliminaron, por lo que el modelo puede aprender parcialmente señales de la fuente.
- El modelo depende mayoritariamente del texto: IndoBERT solo texto no es significativamente peor que el modelo de fusión.
- Cobertura limitada a contenido político indonesio de un único periodo; no hay datos sobre otros dominios, idiomas o periodos.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Debe usarse como ayuda de triaje para verificadores humanos, nunca como veredicto automático de veracidad ni como decisión de moderación.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, especialmente fuera de la distribución de entrenamiento.
- El repositorio solo contiene cabezas: es necesario descargar y fijar las revisiones exactas de los codificadores base indicadas en cada `contract.json` para reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AntoniusJeffri/indonesian-multimodal-hoax-detection
- Repositorio de GitHub con código y documentación: https://github.com/AntoniusJeffri/indonesian-multimodal-hoax-detection
- Código de inferencia (`app/app.py`): https://github.com/AntoniusJeffri/indonesian-multimodal-hoax-detection/blob/main/app/app.py
- Demo en Streamlit: https://indonesian-multimodal-hoax-detection-bzi7q5wxb4bvhticb4fnrb.streamlit.app
- Modelo base IndoBERT: https://huggingface.co/indobenchmark/indobert-base-p1
