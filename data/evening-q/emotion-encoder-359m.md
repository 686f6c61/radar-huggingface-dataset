# evening-q/emotion-encoder-359m

## Resumen

El modelo `evening-q/emotion-encoder-359m` es un clasificador de emociones en texto chino desarrollado por el autor independiente evening-q. Se construye a partir de un modelo de lenguaje chino de 359M de parámetros entrenado desde cero (`E3_350m_3b`) sobre el que se aplica una especialización ligera para predecir, dada una frase corta en chino, probabilidades sobre cinco clases emocionales (`angry`, `fear`, `joy`, `neutral`, `sad`) y una estimación derivada de valencia y activación (V/A).

Su relevancia radica en que es un "research preview" no comercial que documenta de forma inusualmente transparente tanto resultados como limitaciones: reporta accuracy y macro-F1 sobre el conjunto limpio de test de SMP2020-EWECT, incluye resultados negativos (intensity head, "emotional organ" en modo experimental) y advierte explícitamente de que no es un modelo conversacional ni un producto de reconocimiento emocional. No obstante, la licencia de pesos es restrictiva (solo investigación no comercial) y los derechos sobre los datos de entrenamiento están sin verificar, lo que limita su uso en producción.

El modelo no está orientado a generación de texto: es exclusivamente clasificación, con una ventana de truncado de 256 tokens aplicada por el script de inferencia. Su publicación (17/12/2026) y las advertencias sobre disponibilidad de pesos lo sitúan como un artefacto académico más que como un componente listo para despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base: `E3_350m_3b`), con cabeza de clasificación de 5 clases; cabeza experimental opcional de 6 clases + intensidad |
| Parámetros totales | 359M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; el script de inferencia trunca a 256 tokens |
| Tipos de cuantización | no disponible (pesos publicados en PyTorch `.pt`; sin versiones GGUF/ONNX documentadas) |
| Idiomas soportados | chino (`zh`) |
| Licencia | Código: Apache-2.0; pesos: `emotion-encoder-weights-license-v0.1` (non-commercial research) |
| Formato de pesos | PyTorch `.pt` (`organ_v1.pt`, `s3_intensity_head.pt`), BPE32k tokenizer en JSON, `va_map.json`, `s3_norm.npz` |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de unos 359M de parámetros, entrenado desde cero en chino bajo el proyecto `E3_350m_3b` (proyecto emo160 / "情"). Sobre ese backbone se aplica un proceso de especialización ligera para producir el clasificador de emociones `organ_v1`: la salida se proyecta a 5 clases (SMP2020) y, por post-procesado determinista, se mapea a valencia y activación mediante la tabla `va_map.json` con prototipos por clase. Existe además una cabeza experimental de 6 clases (`anxious`, `anticipation`, `calm`, `compassion`, `joy`, `neutral`) más una salida de intensidad continua, entrenada con etiquetas débiles generadas por `qwen1800_v3`.

El tokenizador es BPE con 32k entradas (`bpe32k.json`). Los datos de ajuste provienen de SMP2020-EWECT (test principal), LCCC con etiquetado débil de qwen1800_v3 (cabeza experimental) y weibo4 (solo test de generalización). El autor no documenta uso de RLHF ni DPO; el entrenamiento es supervisado. Una innovación menor es la fórmula `s_t = λ·s_{t-1} + (1−λ)·e_t` incluida en el código como ejemplo aritmético de post-procesado, si bien el propio autor advierte que no hay evidencia experimental de que permita "seguir o dirigir la generación" del modelo anfitrión.

## Capacidades

- Clasificación de emociones en texto corto en chino con cinco clases: `angry`, `fear`, `joy`, `neutral`, `sad`.
- Estimación derivada de valencia y activación (V/A) mediante mapeo por prototipos (no es anotación continua humana).
- Cálculo de `confidence` (máximo de las probabilidades de clase, no calibrado) y `top_emotion`.
- Cabeza experimental opcional (flag `--experimental-six`) que añade tres clases más (`anxious`, `anticipation`, `calm`, `compassion`) y una intensidad continua.
- No dispone de tool calling, function calling, agentes, multilingüe fuera del chino, ni capacidades visuales/audio.
- El autor advierte explícitamente que **no es un modelo conversacional** ni un "órgano emocional" verificado.

## Casos de uso

- **Investigación académica en clasificación de emociones en chino**: uso del modelo como baseline reproductible sobre SMP2020-EWECT, con código y métricas públicas (clean test acc 0.7477 / macro-F1 0.7246) y un informe técnico que documenta resultados negativos.
- **Análisis de corpus de redes sociales en chino (entorno de investigación)**: clasificación exploratoria de publicaciones para estudios en ciencias sociales o computación afectiva, aplicando truncado a 256 tokens por instancia; adecuado porque el modelo viene con tokenizer, pesos y script autocontenidos.
- **Generación de características (features) para modelos supervisados**: utilizar las probabilidades de las 5 clases como representación numérica de un texto, y alimentar con ellas clasificadores posteriores en dominios específicos.
- **Validación de pipelines de evaluación**: el paquete incluye `examples_input.txt` y `examples_outputs.json` que permiten comprobar consistencia de inferencia entre CPU y CUDA, útil como caja de pruebas de infraestructura ML.
- **Formación y docencia**: el proyecto ilustra un ciclo completo de especialización sobre un LM pequeño, con fichas de licencia, checklist de release y notas de atribución de datos, útil para enseñar buenas prácticas de publicación.
- **Estudio comparativo de protocolos de evaluación**: el modelo pública tanto métricas "clean" como métricas con squeleton de test completo, y reporta comparaciones con baselines (bag-of-characters, probeta congelada, entre otros), lo que sirve para enseñar cómo detectar fugas de datos y de qué forma elegir métricas.

## Benchmarks y rendimiento

| Proyecto | Resultado |
|---|---|
| `organ_v1` · SMP2020 5 clases, clean test (n = 2.866) | acc 0.7477 / macro-F1 0.7246 |
| Mismo modelo, test completo (n = 2.976) | acc 0.7530 / macro-F1 0.7289 |
| Baseline de bolsa de caracteres (bag-of-characters) | acc ≈ 0.642 / macro-F1 ≈ 0.600 |
| Sonda congelada S1 (last+mean, 5 semillas) | 0.7191 ± 0.0068 / 0.6855 ± 0.0060 |
| Generalización fuera de dominio, weibo4 3 clases (3.000, balanceado) | acc 0.4833 / macro-F1 0.4733 |
| Cabeza experimental 6 clases qwen1800_v3 (test 271, etiquetas débiles) | acc 0.765 / macro-F1 0.763 (auxiliar) |
| Cabeza de intensidad (test 271) | MAE 0.1111 vs baseline "justo" 0.1092 (no mejora) |
| Calibración de confianza (cabeza 6 clases) | ECE ≈ 0.133 sin calibrar; ≈ 0.0646 con temperatura sobre muestra pequeña |

Nota: la cifra clean excluye 110 de 2.976 instancias con solapamiento Jaccard ≥ 0.5 con el conjunto de entrenamiento. La comparación con bolsa de caracteres es aproximada (≈ +10.6pp acc / +12.5pp macro-F1 para `organ_v1` clean).

## Requisitos de hardware

- El repositorio completo ocupa 1,6 GB (incluye pesos `.pt` del backbone y cabeza opcional).
- Inferencia en CPU es viable y está verificada (torch 2.11.0+cpu, Python 3.12), con salida idéntica a la versión CUDA (torch 2.11.0+cu128) salvo última cifra flotante.
- VRAM estimada: no publicada. Por tamaño de pesos (359M parámetros en fp32 ≈ 1,4 GB, en fp16 no disponible como variante oficial) la inferencia cabría en cualquier GPU consumer con ≥ 2-4 GB libres, y presumiblemente en 8-12 GB con margen amplio; no obstante, el autor no publica métricas de consumo.
- No hay cuantizaciones oficiales (GGUF, AWQ, GPTQ) publicadas; no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI. La única vía documentada es el script `organ_infer.py` sobre PyTorch.
- El paquete está orientado a lotes pequeños (ejemplos de 1 a 5 instancias); no hay datos publicados de latencia ni throughput.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas cuantitativas con otros clasificadores chinos de emociones. Como referencia contextual sin datos numéricos:

| Modelo | Tipo | Parámetros | Idioma | Licencia |
|---|---|---|---|---|
| `evening-q/emotion-encoder-359m` | Clasificador de emociones (encoder Transformer) | 359M | chino | Código Apache-2.0; pesos non-commercial research |
| BERT-base-chinese + cabeza | Clasificador supervisado | ~110M | chino | MIT (base BERT) |
| MacBERT / RoBERTa-chino (HFL) | Encoder chino preentrenado | ~100-300M | chino | Apache-2.0 o MIT |

Los modelos anteriores no han sido evaluados sobre SMP2020-EWECT en la documentación publicada de este proyecto, por lo que no se dispone de cifras comparables. No se ha encontrado alternativa publicada con la misma combinación de 5 clases SMP2020 + V/A + cabeza experimental en el material consultado.

## Limitaciones y advertencias

- **Uso estrictamente no comercial**: los pesos están bajo `emotion-encoder-weights-license-v0.1`, que restringe su empleo a investigación, estudio y evaluación no comerciales. Cualquier uso comercial requiere contacto con el autor.
- **Derechos sobre datos sin verificar**: el autor indica explícitamente que las licencias de SMP2020-EWECT, LCCC y weibo4 no están verificadas y que no dispone de autorización escrita para redistribuir pesos derivados; la publicación se hace "con reserva de retirada".
- **No es un producto de reconocimiento emocional** ni debe usarse para diagnosticar personas, inferir emociones reales, ni en aplicaciones de compañía emocional.
- **Generalización cross-dominio débil**: 0.4833 de accuracy (vs. 0.333 aleatorio) sobre weibo4, muy por debajo del rendimiento en dominio.
- **Textos largos y narrativos**: los documentos citados indican fragilidad; un ejemplo documentado mostraba una narración de 60 caracteres clasificada como `neutral` con confianza 0.996.
- **Confianza sin calibrar**: ECE ≈ 0.133 en la cabeza experimental; la calibración por temperatura reduce a ≈ 0.0646 pero no está aplicada por defecto y no se ha evaluado en el modelo principal.
- **Intensidad no fiable**: MAE 0.1111 frente a baseline justa de 0.1092 (no superado); el autor pide no usar intensidad como salida formal.
- **V/A no son anotaciones humanas continuas**: son producto de mapeo por prototipos de 5 clases, no una estimación afectiva continua.
- **Cabeza "organ" e "interacción"**: los experimentos de "órgano emocional" que implicaban que el anfitrión "recibiese" V/A como señal o que el estado emocional guiase la generación fueron **no concluyentes**; el autor retira la interpretación de esos resultados.
- **Idioma único (chino)**: no hay soporte multilingüe, ni adaptación a dominios en español o inglés.
- **Sesgos**: proceden del dataset SMP2020 y del preentrenamiento; no se ha publicado análisis de sesgos por género, edad, región o contenido.

## Enlaces

- Hugging Face: https://huggingface.co/evening-q/emotion-encoder-359m
- ModelScope: https://modelscope.cn/models/eveningQ/emotion-encoder-359m
- GitHub: https://github.com/evening-q/emotion-encoder-359m
- Licencia de pesos: https://huggingface.co/evening-q/emotion-encoder-359m/blob/main/LICENSE-WEIGHTS.md
- Contacto del autor para licencia comercial: 3176721439@qq.com (asunto "359M Emotion Encoder 权重许可")
- Modelo hermano mencionado (no vinculado en la ficha): `qing-359m-short-chat` (referencia en la model card)
- Documentos técnicos incluidos en el paquete de release: `MODEL_CARD.md`, `TECHNICAL_REPORT.md`, `THIRD_PARTY_DATA_NOTICE.md`, `RELEASE_CHECKLIST.md`, `SHA256SUMS.txt`
