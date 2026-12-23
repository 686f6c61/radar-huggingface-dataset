# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc

## Resumen
semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc es un modelo de lenguaje experimental de 77,2 millones de parametros desarrollado por el usuario dimitarpg13 dentro de la familia SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecanica lagrangiana, con un potencial escalar aprendido y un campo de intercambio de tipo atencion (proyecciones query/key/value, 8 cabezas de 48 dimensiones) que se anade sobre una base sin bloque de atencion convencional. El modelo se entrena sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens y una longitud de bloque de 512.

Su relevancia es puramente investigadora: forma parte de un estudio escalonado (ladder) pre-registrado para medir el efecto de distintos mecanismos de tipo atencion en modelos conservativos. El autor lo describe explicitamente como un instrumento de medida exploratorio, no como una arquitectura propuesta para produccion. El resultado principal es que el campo de intercambio por si solo reduce la perplejidad un 6,0% respecto al modelo conservativo puro, pero anade solo un 0,4% cuando convive con la ruta de registros, lo que sugiere que ambas rutas se sustituyen en gran medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer (potencial escalar + capas CfC/BAOAB, sin bloque de atencion); campo de intercambio tipo atencion con 8 cabezas de 48 dimensiones |
| Parametros totales | 77,2 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de bloque de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); tamano del repo 0,6 GB |

## Arquitectura y entrenamiento
El modelo parte de la base F3.1 (modelo conservativo puro), que combina un potencial aprendido Vθ, un potencial de pares Vφ y canales de contexto ξ, integrados mediante una capa CfC/BAOAB. Todas las fuerzas son gradientes, de modo que el sistema permanece conservativo. Sobre esa base se anade un campo de intercambio que, en cada capa, aplica una fuerza a cada token procedente de los tokens anteriores, construida al estilo de la atencion: proyecciones por cabeza de query, key y value, pesos de enrutamiento a partir del coseno de query y key multiplicado por una escala aprendida por cabeza, y una matriz de lectura de vuelta al estado. Los pesos de enrutamiento se mantienen fijos respecto al estado que se mueve, de forma que la fuerza es el gradiente exacto de un potencial y el modelo sigue siendo conservativo.

El enrutamiento esta endurecido como en G3′: queries y keys normalizadas, escala limitada a 100 y recorte de gradiente de 0,3. Las escalas aprendidas por cabeza van de 11,7 a 21,4, ninguna cerca del limite. Los 32 registros se construyen y escriben, con un termino de repulsion entre ellos (coeficiente 0,05) durante el entrenamiento, pero nada los lee hacia los tokens, por lo que no afectan a la prediccion. El entrenamiento usa 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo presupuesto, corpus (OpenWebText), tokenizador y lotes de validacion que el resto de modelos de la tabla comparativa. La ejecucion se realizo en una sesion de Colab, a 1,60 s/paso (14,5 horas), con 0 activaciones de watchdog, 0 picos y un 11,1% de aciertos de recorte (72 de 650 pasos registrados, norma maxima 1,24). El monitor de fugas SCAF dio resultado CLEAN en las siete auditorias realizadas.

## Capacidades
- Generacion de texto en ingles con longitud de bloque de 512 tokens.
- Razonamiento y modelado de lenguaje de nivel investigador, medido por perplejidad en OpenWebText.
- Mecanismo de tipo atencion implementado como campo de intercambio conservativo (8 cabezas, 48 dimensiones).
- Registros internos (32) que se escriben pero no se leen en este modelo concreto.
- Capacidad de copia e induccion limitada: el campo de intercambio mantiene una capacidad de copia de 2,61 nats en posiciones de induccion (umbral pre-registrado 1,74).
- No se documentan soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Investigacion sobre mecanismos de atencion en modelos conservativos: el modelo sirve como punto de medida en el estudio escalonado para aislar el efecto del campo de intercambio frente a la ruta de registros.
- Ablacion controlada de arquitecturas: al compartir presupuesto de tokens, corpus, tokenizador y lotes de validacion con los demas modelos de la familia, permite comparaciones limpias de perplejidad (54,27 frente a 52,90 y 53,12).
- Validacion de modelos fisico-informados: util para comprobar si las fuerzas derivadas de un potencial escalar pueden sostener modelado de lenguaje competitivo sin bloque de atencion.
- Reproduccion de estudios pre-registrados: el modelo documenta seis predicciones fijadas antes del entrenamiento, lo que lo hace adecuado para replicar y auditar metodologia de investigacion.
- Experimentos de interpretabilidad de registros: aunque los registros no se leen en este modelo, la variante con lectura de registros (G3′) permite estudiar su contribucion por contraste.
- Docencia y divulgacion de arquitecturas no-transformer: como ejemplo funcional y de tamano manejable (77,2 M, repo de 0,6 GB) de integracion lagrangiana con fuerzas de tipo atencion.

## Benchmarks y rendimiento

| Modelo | Perplejidad asentada (OpenWebText, bloque 512) | Frente a este modelo | Frente a GPT-2 | Parametros |
|---|---:|---:|---:|---:|
| Este modelo (XRB-F: campo de intercambio, sin lectura de registros) | 54,27 | — | 1,090× | 77,2 M |
| G3′ (este modelo con ruta de registros) | 52,90 | +2,6% | 1,062× | 77,4 M |
| G2 (ruta de registros en lugar del campo) | 53,12 | +2,2% | 1,066× | 76,8 M |
| F3.1 (este modelo sin el campo) | 57,76 | -6,0% | 1,160× | 76,6 M |
| Brazo gpt2-matched (L=8) | 49,81 | +9,0% | 1,000× | 33,7 M |

Notas del autor: la perplejidad asentada es la media de las tres ultimas evaluaciones (54,20; 54,39; 54,22); la mejor fue 52,50 en el paso 31.000 y la final 54,22. Evaluaciones consecutivas al final difieren en torno a ±1 PPL. En el paso 3.000 el valor fue 114,76, frente a 113,52 de G3′ y 127,73 de F3.1. El autor indica que el campo de intercambio por si solo es una ruta real pero mas debil: reduce la perplejidad un 6,0%, mientras que la ruta de registros la reduce un 8,0%; junto a los registros solo anade un 0,4%. Los seis criterios pre-registrados se cumplieron. Los datos proceden del model-index del autor y no estan verificados (verified: false).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 77,2 M de parametros y repo de 0,6 GB, la inferencia en precision completa o media deberia caber con holgura en GPU de consumo, pero el autor no publica cifras.
- GPU recomendadas: no disponibles; el entrenamiento se realizo en una sesion de Colab, lo que sugiere hardware de gama media de consumo o similar.
- Cabe en GPU de consumo: si, por tamano (77,2 M de parametros), aunque no hay confirmacion del autor.
- Opciones de despliegue: no disponibles; la libreria declarada es pytorch y no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el unico dato de tiempo es 1,60 s/paso durante el entrenamiento en Colab (14,5 horas para 32.500 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OpenWebText) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (XRB-F) | 77,2 M | 512 | 54,27 | CC-BY-4.0 | Hugging Face |
| G3′ | 77,4 M | 512 | 52,90 | No disponible | Hugging Face |
| G2 | 76,8 M | 512 | 53,12 | No disponible | Hugging Face |
| F3.1 | 76,6 M | 512 | 57,76 | No disponible | Hugging Face |
| gpt2-matched (L=8) | 33,7 M | 512 | 49,81 | No disponible | Hugging Face |

Los modelos comparables pertenecen todos a la misma familia SemSimula y al mismo estudio escalonado, con presupuesto de tokens identico. No se dispone de comparativas con modelos externos de la misma categoria (modelos conservativos o energy-based de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias
- Es un instrumento de investigacion exploratorio, segun el propio autor, no una arquitectura propuesta ni un modelo listo para produccion.
- Solo soporta ingles.
- Longitud de contexto limitada a 512 tokens.
- Perplejidad (54,27) claramente peor que el brazo gpt2-matched de 33,7 M (49,81), un 9,0% de diferencia con casi el doble de parametros.
- Riesgo de alucinacion no evaluado; no hay datos de tareas generativas, solo perplejidad.
- Sesgos conocidos no documentados; el corpus es OpenWebText, con los sesgos propios de texto web en ingles.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el proposito declarado es investigador.
- Los resultados de benchmark no estan verificados (verified: false) y proceden unicamente del autor.
- La varianza entre evaluaciones consecutivas es de ±1 PPL, por lo que diferencias pequenas (como el 0,4% frente a G2) deben interpretarse con cautela.
- No hay informacion sobre cuantizacion, despliegue en servidores de inferencia ni rendimiento en tareas fuera de modelado de lenguaje.
- La ruta de registros no afecta a la prediccion en este modelo, lo que limita su utilidad si se esperaba un comportamiento de memoria interna.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc
- Modelo base F3.1: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Variante G3′ (con ruta de registros): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Variante G2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas de costes de eliminacion de acoplamiento (repositorio del paper): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md#n-removal-cost
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
