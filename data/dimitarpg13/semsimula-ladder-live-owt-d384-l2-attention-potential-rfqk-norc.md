# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc

## Resumen

semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro de la familia SemSimula, un programa experimental que estudia mecanismos de atención en modelos conservativos de inspiración física. No es un transformer: se trata de un modelo basado en energía que integra fuerzas mediante una capa CfC/BAOAB (mecánica lagrangiana), donde cada fuerza es el gradiente exacto de un potencial escalar aprendido. Este ejemplar concreto (XRB-F) añade un campo de intercambio tipo atención endurecido sobre la base conservativa pura, sin lectura de registros.

El modelo tiene 77,2 millones de parámetros, longitud de contexto de 512 tokens (bloque de entrenamiento), vocabulario y tokenizador de GPT-2, y está entrenado exclusivamente en inglés sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos × 32 × 512). Su propósito declarado por el autor es ser un instrumento de medida exploratorio para ablaciones de mecanismos, no una arquitectura propuesta para producción.

Es relevante ahora porque completa una comparación factorial 2×2 entre dos rutas tipo atención (campo de intercambio y ruta de registros) bajo presupuesto de tokens idéntico, con pre-registro de hipótesis antes del primer paso de entrenamiento. Alcanza una perplejidad de validación de 54,27 en OpenWebText (bloque 512), un 9,0% peor que el brazo GPT-2 emparejado en parámetros de la misma familia, lo que lo sitúa como objeto de estudio más que como modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservativo basado en energía (no transformer): potencial aprendido Vθ, potencial de pares Vφ, canales de contexto ξ, integrados por capa CfC/BAOAB; campo de intercambio tipo atención con 8 cabezas de anchura 48 |
| Parametros totales | 77,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (repo de 0,6 GB, libreria pytorch; la model card no especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura abandona el transformer en favor de un sistema dinámico conservativo. Cada capa integra, mediante un paso CfC/BAOAB, fuerzas derivadas de tres componentes: un potencial escalar aprendido Vθ, un potencial de pares Vφ y canales de contexto ξ. El campo de intercambio añade, en cada capa, una fuerza sobre cada token procedente de los tokens anteriores, construida de forma análoga a la atención: proyecciones query, key y value por cabeza (8 cabezas de anchura 48), pesos de enrutamiento a partir del coseno entre query y key multiplicado por una escala aprendida por cabeza, y una matriz de lectura de vuelta al estado. La clave para mantener la conservatividad es que los pesos de enrutamiento se mantienen fijos respecto al estado que se mueve, de modo que la fuerza resultante es el gradiente exacto de un potencial. El enrutamiento está endurecido: queries y keys normalizadas, escala limitada a 100 y recorte de gradiente de 0,3; las escalas aprendidas finales van de 11,7 a 21,4, ninguna cerca del límite.

El entrenamiento usa exactamente 532.480.000 tokens de OpenWebText (32.500 pasos, batch 32, bloque 512), el mismo corpus, tokenizador y lotes de validación que el resto de la escalera de ablación, sin que ningún modelo se entrene más que otro. La ejecución se realizó en una sola sesión de Colab a 1,60 s/paso (14,5 horas), con 0 activaciones del watchdog y 0 picos; el 11,1% de los pasos registrados (72 de 650) alcanzaron el recorte de gradiente, con norma máxima de 1,24, todos entre los pasos 11.600 y 27.950. No se menciona RLHF ni DPO. El modelo conserva los 32 registros construidos y escritos de la base F3.1, con un término de repulsión entre ellos (coeficiente 0,05) durante el entrenamiento, pero ninguna ruta los lee hacia los tokens, por lo que no pueden afectar a la predicción. Un monitor de fugas SCAF (SCAF leak monitor) se mantuvo limpio en las siete auditorías (5k a 30k y 32,5k), con perturbación futura exactamente 0 y coste de fuga ≤ 8,4e-5 nats.

## Capacidades

- Generación de texto autoregresiva en inglés sobre secuencias de hasta 512 tokens.
- Modelado de lenguaje a nivel de token con perplejidad medida en OpenWebText.
- Ruta de atención implícita vía campo de intercambio: agregación de información de tokens anteriores mediante pesos coseno normalizados y escala aprendida por cabeza.
- Conservatividad controlada: todas las fuerzas aplicadas son gradientes exactos de un potencial, propiedad verificada por diseño y por el monitor de causalidad.
- Capacidad de copia e inducción: el autor reporta 2,61 nats de coste en posiciones de inducción (umbral 1,74), lo que indica que el campo sirve para copiar patrones.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; no se documenta ninguna de estas capacidades.
- Multilingüismo limitado al inglés; no hay evidencia de transferencia a otros idiomas.

## Casos de uso

- Ablación de mecanismos de atención: el modelo sirve para medir cuánto aporta una ruta tipo atención (campo de intercambio) frente a otra (ruta de registros) bajo presupuesto de tokens idéntico; su valor está en la comparación controlada, no en el despliegue.
- Investigación en modelos conservativos: permite estudiar si imponer que cada fuerza sea el gradiente de un potencial degrada la calidad del modelado de lenguaje, con una referencia cuantitativa de perplejidad (54,27 frente a 57,76 sin el campo).
- Reproducción de experimentos pre-registrados: las seis predicciones fijadas antes del entrenamiento están documentadas y verificadas, lo que lo hace útil como caso de estudio de metodología científica en IA.
- Estudio de sustitución entre rutas: al comparar con G2 y G3′ se puede analizar por qué dos mecanismos distintos (campo y registros) se sustituyen casi por completo (0,4% de mejora al combinarlos).
- Análisis de estabilidad de entrenamiento: los registros de recorte de gradiente y del watchdog permiten estudiar la dinámica de optimización en arquitecturas no transformer con integradores físicos.
- Docencia y divulgación: como ejemplo didáctico de modelo basado en energía con atención conservativa, útil en cursos avanzados de arquitecturas alternativas al transformer.
- Generación de texto de baja exigencia en inglés: puede producir continuaciones de texto sobre OpenWebText, aunque su perplejidad y su contexto de 512 tokens lo hacen inadecuado para aplicaciones reales.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Modelo | Perplejidad (OpenWebText, bloque 512, asentada) | Relativo a este modelo | Parámetros |
|---|---:|---:|---:|
| Este modelo (XRB-F: campo de intercambio, sin lectura de registros) | 54,27 | — | 77,2 M |
| G3′ (este modelo con ruta de registros) | 52,90 | +2,6% | 77,4 M |
| G2 (ruta de registros en lugar del campo) | 53,12 | +2,2% | 76,8 M |
| F3.1 (este modelo sin el campo) | 57,76 | -6,0% | 76,6 M |
| Brazo gpt2-matched (L=8) | 49,81 | +9,0% | 33,7 M |

La perplejidad asentada es la media de las tres últimas evaluaciones (54,20, 54,39, 54,22); el mejor valor fue 52,50 en el paso 31.000 y el final 54,22, con variación de ±1 PPL entre evaluaciones consecutivas. En el paso 3.000: 114,76 frente a 113,52 de G3′ y 127,73 de F3.1. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 77,2 M de parámetros, en fp32 ocuparía aproximadamente 0,31 GB de pesos, y en fp16 unos 0,15 GB, a lo que habría que sumar el estado del integrador y los buffers de los 32 registros y el campo de intercambio.
- GPU recomendadas: cualquier GPU consumer moderna basta por tamaño; el entrenamiento se realizó en una sesión de Colab (GPU no especificada) a 1,60 s/paso.
- Cabe en GPU consumer: sí, por tamaño; sin embargo, no hay confirmación de que existan kernels optimizados para la capa CfC/BAOAB fuera del código de entrenamiento del autor.
- Opciones de despliegue: no disponible; la model card solo declara PyTorch y no menciona vLLM, llama.cpp, Ollama ni TGI, que además no soportan esta arquitectura no transformer de forma nativa.
- Latencia y throughput: no disponibles; el único dato es 1,60 s/paso durante el entrenamiento, no representativo de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (XRB-F) | 77,2 M | 512 | 54,27 | CC BY 4.0 | Hugging Face |
| G3′ (misma familia, con registros) | 77,4 M | 512 | 52,90 | CC BY 4.0 | Hugging Face |
| G2 (misma familia, solo registros) | 76,8 M | 512 | 53,12 | CC BY 4.0 | Hugging Face |
| gpt2-matched (L=8, misma familia) | 33,7 M | 512 | 49,81 | no disponible en la informacion | Hugging Face |

La comparación con GPT-2 estándar (124 M) no se ha publicado en la información disponible; el autor solo ofrece el cociente frente al brazo gpt2-matched de su propia escalera (1,090× en perplejidad). No se dispone de comparaciones con modelos de la misma categoría fuera de la familia SemSimula.

## Limitaciones y advertencias

- El propio autor lo describe como instrumento de medida exploratorio, no como arquitectura propuesta ni modelo listo para producción.
- Perplejidad de 54,27 en OpenWebText, un 9,0% peor que el brazo GPT-2 emparejado de 33,7 M de parámetros de la misma familia.
- Contexto muy corto (512 tokens), insuficiente para la mayoría de aplicaciones reales.
- Solo inglés; no hay evidencia de capacidades multilingües.
- Sin datos de sesgos, toxicidad o alucinación; al entrenarse en OpenWebText (texto web sin filtrar), es probable que herede sesgos del corpus, aunque no se han medido.
- No soporta tool calling, agentes, visión ni razonamiento multi-paso.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero el modelo no está validado para ello.
- El resultado de perplejidad está marcado como no verificado (`verified: false`) y procede del propio autor.
- La varianza entre evaluaciones consecutivas es de ±1 PPL, por lo que diferencias del orden del 2-6% deben interpretarse con cautela.
- La arquitectura no transformer implica que las herramientas estándar (vLLM, llama.cpp, Ollama, TGI) no lo soportan de forma nativa; el despliegue requeriría código propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc
- Modelo base F3.1: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Modelo G3′ (con ruta de registros): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Modelo G2 (solo registros): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del artículo y notas complementarias: https://github.com/dimitarpg13/semsimula-paper
- Notas sobre costes de eliminación de acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
