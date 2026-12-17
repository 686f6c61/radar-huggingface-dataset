# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc

## Resumen

`semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc` es un modelo de lenguaje experimental de 77,2 millones de parámetros desarrollado por el usuario dimitarpg13 dentro de la familia SemSimula, un programa de investigación sobre modelos de lenguaje conservativos (basados en potenciales escalares y mecánica lagrangiana) en lugar de transformers convencionales. El modelo se entrenó sobre OpenWebText con un presupuesto fijo de 532,48 millones de tokens y sirve como instrumento de medida para estudiar mecanismos de atención en arquitecturas no-transformer.

Su relevancia radica en que aísla una única variante arquitectónica —un campo de intercambio tipo atención con proyecciones query/key/value por cabeza, sin lectura de registros— dentro de un estudio de ablación pre-registrado que compara rutas alternativas de atención sobre una misma base conservativa. El resultado publicado es una perplejidad de validación de 54,27, un 6,0 % mejor que la base conservativa sin campo de intercambio (57,76) pero un 2,6 % peor que la variante con ruta de registros (52,90).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer: potencial aprendido Vθ, potencial de pares Vφ, canales de contexto ξ, integrados por capa CfC/BAOAB, más campo de intercambio tipo atención (8 cabezas de ancho 48) |
| Parametros totales | 77,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluación a bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería: pytorch; repo de 0,6 GB) |

## Arquitectura y entrenamiento

La arquitectura es una variante conservativa de la familia SemSimula: cada fuerza que actúa sobre el estado de un token es el gradiente exacto de un potencial, de modo que el sistema conserva energía. Sobre la base F3.1 (potencial aprendido, potencial de pares y canales de contexto integrados con el esquema CfC/BAOAB) este modelo añade un campo de intercambio por capa construido de forma análoga a la atención: proyecciones query, key y value por cabeza (8 cabezas de ancho 48), pesos de enrutamiento a partir del coseno entre query y key multiplicado por una escala aprendida por cabeza, y una matriz de lectura de vuelta al estado. Los pesos de enrutamiento se mantienen fijos respecto al estado que se mueve, lo que garantiza que la fuerza sea el gradiente exacto de un potencial. El enrutamiento está endurecido: queries y keys normalizadas, escala limitada a 100 y recorte de gradiente de 0,3; las escalas aprendidas por cabeza quedaron entre 11,7 y 21,4, ninguna cerca del límite.

El entrenamiento utilizó exactamente 532.480.000 tokens (32.500 pasos × 32 × 512) sobre OpenWebText, con el mismo presupuesto, corpus, tokenizador y lotes de validación que el resto de modelos de la escalera comparativa. Se ejecutó en una única sesión de Colab a 1,60 s/paso (14,5 horas), con 0 activaciones de watchdog, 0 picos y un 11,1 % de pasos con recorte de gradiente (72 de 650 pasos registrados, norma máxima 1,24, entre los pasos 11.600 y 27.950). El modelo incluye 32 registros que se construyen y escriben durante el entrenamiento (con un término de repulsión de coeficiente 0,05), pero ninguna ruta los lee hacia los tokens, por lo que no afectan a la predicción. Un monitor de fugas de causalidad SCAF dio resultado CLEAN en las siete auditorías (de 5k a 30k y 32,5k), con perturbación futura exactamente 0 y coste de fuga ≤ 8,4e-5 nats.

## Capacidades

- Generación de texto autorregresiva en inglés (pipeline `text-generation`).
- Modelado de lenguaje causal con contexto de evaluación de 512 tokens.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (único idioma declarado).
- No es un modelo de propósito general: está diseñado como instrumento de investigación para estudiar mecanismos de atención en modelos conservativos.

## Casos de uso

- Investigación sobre mecanismos de atención en arquitecturas no-transformer: el modelo aísla el efecto de un campo de intercambio tipo atención sobre una base conservativa, permitiendo comparar directamente contra variantes con ruta de registros (G2, 53,12) o sin campo (F3.1, 57,76).
- Estudios de ablación reproducibles: el presupuesto de tokens está fijado en 532,48 millones y compartido con toda la escalera, lo que permite comparaciones controladas de perplejidad entre variantes.
- Experimentos de modelos basados en energía y física informada: el modelo sirve como banco de pruebas para validar que las fuerzas son gradientes exactos de un potencial y que la conservatividad se mantiene con enrutamiento fijo.
- Auditoría de causalidad y fugas de información: el monitor SCAF incluido permite verificar que el modelo no filtra información futura, útil en investigación de modelado causal.
- Análisis de costes de eliminación de mecanismos: los datos publicados de coste de eliminación (1,16 nats en posiciones novedosas, 2,61 nats en posiciones de inducción) permiten estudiar cómo cada ruta contribuye a la pérdida.
- Reproducción de experimentos pre-registrados: las seis predicciones fijadas antes del entrenamiento están documentadas, lo que facilita replicar el protocolo en otros corpus o escalas.

## Benchmarks y rendimiento

| Modelo | PPL asentada (OpenWebText, bloque 512) | Frente a este modelo | Frente a GPT-2 | Parámetros |
|---|---:|---:|---:|---:|
| Este modelo (XRB-F: campo de intercambio, sin lectura de registros) | 54,27 | — | 1,090× | 77,2 M |
| G3′ (este modelo con ruta de registros) | 52,90 | +2,6 % | 1,062× | 77,4 M |
| G2 (ruta de registros en lugar del campo) | 53,12 | +2,2 % | 1,066× | 76,8 M |
| F3.1 (este modelo sin campo) | 57,76 | −6,0 % | 1,160× | 76,6 M |
| Brazo gpt2-matched (L=8) | 49,81 | +9,0 % | 1,000× | 33,7 M |

La métrica "asentada" es la media de las tres últimas evaluaciones (54,20; 54,39; 54,22); el mejor valor fue 52,50 en el paso 31.000 y el final 54,22. Las evaluaciones consecutivas cerca del final difieren en torno a ±1 PPL. En el paso 3.000 el modelo marcó 114,76, frente a 113,52 de G3′ y 127,73 de F3.1. El campo de intercambio por sí solo reduce la perplejidad de la base conservativa un 6,0 %, mientras que la ruta de registros por sí sola la reduce un 8,0 %; junto a los registros el campo aporta solo un 0,4 % adicional (G3′ frente a G2).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 77,2 M de parámetros en precisión completa el peso ronda los 0,3 GB, y en FP16 aproximadamente 0,15 GB, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una sesión de Colab, lo que indica que el modelo cabe en hardware de consumo.
- Cabe en GPU de consumo: sí, por tamaño (77,2 M de parámetros), aunque no se especifican modelos concretos.
- Opciones de despliegue: no disponible; el modelo usa PyTorch y una arquitectura no-transformer, por lo que no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo reporta 1,60 s/paso durante el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (XRB-F) | 77,2 M | no disponible | 54,27 | CC-BY-4.0 | Hugging Face |
| G3′ (con ruta de registros) | 77,4 M | no disponible | 52,90 | no disponible | Hugging Face |
| G2 (ruta de registros) | 76,8 M | no disponible | 53,12 | no disponible | Hugging Face |
| F3.1 (sin campo) | 76,6 M | no disponible | 57,76 | no disponible | Hugging Face |
| gpt2-matched (L=8) | 33,7 M | no disponible | 49,81 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un modelo de investigación exploratorio, no una arquitectura propuesta para producción; el propio autor lo describe como instrumento de medida.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La perplejidad publicada (54,27) no está verificada (`verified: false` en el model-index) y las evaluaciones consecutivas varían en torno a ±1 PPL.
- La ventana de contexto no está documentada; la evaluación se realizó a bloques de 512 tokens.
- El modelo arrastra 32 registros que se escriben pero no se leen, lo que supone parámetros y cómputo sin efecto en la predicción.
- No hay información sobre cuantización, despliegue en servidores de inferencia ni soporte de tool calling o agentes.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser un modelo pequeño entrenado en OpenWebText, es esperable un rendimiento limitado fuera de tareas de modelado de lenguaje.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se documentan restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc
- Modelo base F3.1: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Variante G3′: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Variante G2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas del paper (costes de eliminación): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md#n-removal-cost
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
