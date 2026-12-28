# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc

## Resumen

`semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario `dimitarpg13` dentro de la familia SemSimula (generación 3, también denominada Gen 3). No es un transformer: sustituye el bloque de atención estándar por una formulación de mecánica lagrangiana con un potencial escalar aprendido, integrada mediante un paso CfC/BAOAB, de modo que todas las fuerzas son gradientes exactos de un potencial. Se trata de una herramienta de medición para estudiar mecanismos "similares a la atención" en modelos conservativos, no de una arquitectura propuesta para producción.

El modelo concreto añade a la base conservativa pura (F3.1) un "exchange field" endurecido (XRB-F): una ruta similar a la atención con 8 cabezas de ancho 48, con proyecciones query/key/value y pesos de enrutamiento derivados del coseno entre query y key multiplicado por una escala aprendida por cabeza. No incluye lectura de registros (no register read), lo que lo convierte en una ablación limpia para aislar el efecto del campo de intercambio frente a la ruta de registros.

Tiene 77,2 millones de parámetros y se ha entrenado con un presupuesto fijo de 532.480.000 tokens (32.500 pasos × 32 × 512) sobre OpenWebText, exactamente el mismo que el resto de modelos de la escalera experimental. Su relevancia ahora mismo es metodológica: completa una comparación 2 × 2 preregistrada entre las dos rutas similares a la atención de esta familia y permite medir cuánto aporta cada una al modelado del lenguaje sin cambiar nada más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservativa tipo Lagrangiano / energy-based, sin bloque de atención ni transformer; integración CfC/BAOAB con paso mecánico lagrangiano; exchange field con 8 cabezas de 48 |
| Parametros totales | 77,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | bloques de 512 tokens (longitud de entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos PyTorch (`pytorch`, repo de 0,6 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo no utiliza bloques de atención tradicionales. Parte de la base F3.1, que dispone de un potencial escalar aprendido Vθ, un potencial de pares Vφ y canales de contexto ξ, integrados en cada capa con un paso CfC/BAOAB. Todas las fuerzas son gradientes de potenciales, lo que mantiene la propiedad conservativa. Sobre esa base se añade un exchange field en cada capa que ejerce una fuerza sobre cada token proveniente de los tokens anteriores, construido como una atención: proyecciones por cabeza de query, key y value (8 cabezas de ancho 48), pesos de enrutamiento calculados como el coseno de query y key multiplicado por una escala aprendida por cabeza, y una matriz de lectura de vuelta al estado.

La clave para mantener el carácter conservativo es que los pesos de enrutamiento se mantienen fijos respecto al estado que se mueve, de manera que la fuerza resultante es el gradiente exacto de un potencial. El enrutamiento está endurecido como en G3′: queries y keys normalizadas, escala limitada a un máximo de 100 y recorte de gradiente de 0,3. Las escalas aprendidas por cabeza quedaron entre 11,7 y 21,4, ninguna cerca del límite. No hay lectura de registros: los 32 registros se construyen y se escriben, y durante el entrenamiento actúa una pequeña repulsión entre ellos (coeficiente 0,05), pero nada los lee hacia los tokens, por lo que no influyen en la predicción.

El entrenamiento consistió en 32.500 pasos × 32 de tamaño de lote × 512 tokens = 532.480.000 tokens sobre OpenWebText, con la misma semilla, corpus, tokenizador y lotes de validación que el resto de modelos de la tabla comparativa. Se hizo una sesión de Colab, ejecución desde cero, 1,60 s por paso (aproximadamente 14,5 horas en total). El registro de salud de la ejecución indica 0 activaciones del watchdog, 0 picos y un 11,1 % de clip-hit (72 de 650 pasos registrados, norma máxima 1,24, todos entre los pasos 11.600 y 27.950). El monitor de fugas causales SCAF aparece como CLEAN en las siete auditorías (de 5k a 30k y a 32,5k). No se menciona RLHF, DPO ni fine-tuning por instrucciones.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`), evaluada con precisión de perplejidad sobre OpenWebText.
- Modelado de lenguaje con enrutamiento de tipo atención "fijo" (routing congelado) para mantener conservatividad.
- Herramienta experimental de medición (measuring instrument): sirve para ablaciones de mecanismos de atención en modelos conservativos, no para tareas de usuario final.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento de múltiples pasos.
- Capacidad multilingüe no disponible: solo inglés.
- No se documentan capacidades de visión, audio, código, matemáticas ni "modo de pensamiento" explícito.

## Casos de uso

- Estudio de ablación de mecanismos de atención: usar este modelo junto con G3′, G2 y F3.1 para medir el efecto aislado del exchange field frente a la ruta de registros, gracias a que todos comparten corpus, tokenizador y presupuesto de entrenamiento.
- Investigación en modelos conservativos: validar que una fuerza construida con pesos de enrutamiento congelados se comporta como gradiente de un potencial y observar los efectos de la clip de gradiente y de las escalas por cabeza.
- Reproducción de un experimento preregistrado: el modelo forma parte de una prueba preregistrada sobre las seis predicciones registradas en `Exchange_Field_Routes_XR.md`, por lo que se puede usar como referencia de replicabilidad.
- Análisis del papel de la ruta de registros (Fock-space / virtual registers): al no leer los registros en la predicción, sirve para comparar con G2 (que los lee) y cuantificar la sustituibilidad entre ambas rutas (0,4 % de mejora cuando convive con ellos).
- Benchmarking de perplexidad en corpus públicos de texto: su PPL estable de validación de 54,27 sobre OpenWebText permite situarla frente a GPT-2 y frente a los 33,7 M de parámetros del brazo `gpt2-matched` (PPL 49,81), con ventaja en parámetros para el modelo conservativo.
- Monitoreo de causales (leak monitoring): integrar el modelo en pipelines con auditorías SCAF para comprobar que las modificaciones estructurales no introducen fugas hacia el futuro.
- No es adecuado para aplicaciones de producción, atención al cliente, código o generación controlada de texto, ya que su propósito explícito es ser un instrumento de investigación.

## Benchmarks y rendimiento

| Modelo | PPL estable (OpenWebText, bloque 512) | vs. GPT-2 | Parámetros |
|---|---:|---:|---:|
| **Este modelo** (XRB-F: campo de intercambio, sin lectura de registros) | **54,27** | 1,090× | 77,2 M |
| G3′ (este modelo con ruta de registros) | 52,90 | 1,062× | 77,4 M |
| G2 (ruta de registros en lugar del campo) | 53,12 | 1,066× | 76,8 M |
| F3.1 (este modelo sin campo) | 57,76 | 1,160× | 76,6 M |
| `gpt2-matched` (L=8) | 49,81 | 1,000× | 33,7 M |

Respecto de la métrica: la PPL "estable" es la media de las tres últimas evaluaciones (54,20, 54,39, 54,22); el mejor valor fue 52,50 en el paso 31.000 y el final 54,22. Evaluaciones consecutivas cerca del final difieren en alrededor de ±1 de PPL. En el paso 3.000, la PPL era 114,76, frente a 113,52 de G3′ y 127,73 de F3.1. Los resultados de benchmark declarados en la model card aparecen como no verificados (`verified: false`).

## Requisitos de hardware

- Peso del repositorio de 0,6 GB; con 77,2 M de parámetros, la inferencia en fp16/fp32 ocupa del orden de 150-310 MB de memoria para los pesos, más los estados de contexto.
- Cabe con holgura en cualquier GPU de consumo actual (RTX 3060 12 GB, RTX 4090 24 GB, A100/H100 para producción), siempre que el software soporte el modelo; no se indican requisitos de VRAM concretos.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; es una implementación PyTorch con arquitectura no estándar (sin bloque de atención de transformer) y se distribuye con la librería `pytorch`, por lo que requiere código del autor.
- El entrenamiento descrito se ejecutó en una sesión de Colab a 1,60 s por paso, lo que da una referencia orientativa del coste de inferencia en GPU de consumo.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (XRB-F) | Conservativo + exchange field, sin registros | 77,2 M | 54,27 | CC-BY-4.0 | Hugging Face |
| G3′ (`dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk`) | Conservativo + exchange field + ruta de registros | 77,4 M | 52,90 | CC-BY-4.0 | Hugging Face |
| G2 (`dimitarpg13/semsimula-ladder-live-owt-d384-l2-none`) | Conservativo + ruta de registros en lugar del campo | 76,8 M | 53,12 | CC-BY-4.0 | Hugging Face |
| F3.1 (`dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc`) | Conservativo puro, sin campo ni registros | 76,6 M | 57,76 | CC-BY-4.0 | Hugging Face |
| `gpt2-matched` (`dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched`) | Transformer GPT-2 de referencia, L=8 | 33,7 M | 49,81 | No disponible | Hugging Face |

Los cuatro modelos de la familia SemSimula comparten corpus, tokenizador, lotes de validación y presupuesto de 532,48 M tokens, por lo que la comparación de PPL es directamente comparable. Frente al `gpt2-matched` de la misma escalera, este modelo necesita 77,2 M de parámetros para una PPL de 54,27 frente a los 33,7 M y 49,81 del modelo GPT-2 sin entrenamiento previo.

## Limitaciones y advertencias

- Es un modelo de investigación y una herramienta de medición, no una arquitectura propuesta ni un modelo pensado para uso real en aplicaciones.
- Todos los resultados de benchmark están declarados por el autor y no verificados (`verified: false`); las diferencias between modelos cercanos (por ejemplo, 54,27 frente a 53,12) pueden estar dentro de la variación de ±1 PPL entre evaluaciones consecutivas.
- Solo admiten inglés; no hay soporte multilingüe.
- La ventana de contexto se limita a bloques de 512 tokens durante entrenamiento y evaluación.
- No hay información sobre sesgos ni sobre riesgo de alucinación; al ser un modelo de 77 M parámetros entrenado con 532,48 M tokens sobre OpenWebText, no hay garantía de calidad en generación abierta.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el autor recalca el carácter experimental. No hay aviso de restricciones adicionales.
- No hay documentación de cuantizaciones, pesos en safetensors o GGUF, ni de integración con servidores de inferencia estándar; la arquitectura no estándar puede requerir código específico.
- Se advierte que la lectura de registros está desactivada: los 32 registros se construyen y escriben pero no afectan a la predicción; no asumir que el modelo aprovecha esa ruta.
- El entrenamiento se realizó en Colab en aproximadamente 14,5 horas y con un registro de clip-hit del 11,1 %, lo que indica inestabilidad puntual en la optimización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc
- Modelo base F3.1: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Modelo G3′ (con ruta de registros): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Modelo G2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Modelo de referencia GPT-2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas de preregistro y costes de eliminación (repositorio del autor): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- Paper, blog o demo adicional: no disponibles en la información proporcionada.
