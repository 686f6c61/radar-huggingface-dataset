# fermm92/Llama-3.2-1B-Naimer-LoRA

## Resumen

Llama-3.2-1B-Naimer-LoRA es un adaptador PEFT (LoRA) de 3,4 MB entrenado por el usuario fermm92 sobre el modelo base unsloth/Llama-3.2-1B, una copia sin cuantizar de Llama 3.2 1B de Meta. No es un modelo conversacional ni un generador de texto libre: es un modelo base adaptado especificamente para puntuar (scoring) candidatos de texto en ingles dentro de Naimer Keyboard, un teclado que mapea cada columna fisica de teclas a una tecla de la fila home. Un decodificador independiente genera y ordena las lecturas posibles, y este adaptador se encarga de puntuarlas.

El adaptador aplica LoRA de rango 8 y alpha 16 sobre las proyecciones q_proj y v_proj, con 851.968 parametros entrenables y dropout cero. Se entreno con minimum-risk training sobre 28.050 grupos candidatos generados a partir de reproducciones completas de conversaciones publicas convertidas en flujos de teclas sinteticos con errores simulados (sustituciones adyacentes, omisiones, repeticiones, intercambios y espacios perdidos).

Su relevancia es acotada pero concreta: demuestra una aplicacion de ajuste fino de un modelo de 1B para una tarea de correccion de texto en un teclado alternativo, con una reduccion relativa del error de palabra del 22,2% frente al modelo base en el benchmark publicado por el autor. Es un lanzamiento de investigacion no comercial, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) con adaptador LoRA sobre q_proj y v_proj |
| Parametros totales | No disponible para el adaptador; el modelo base Llama 3.2 1B tiene 1.240 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 1B) |
| Tipos de cuantizacion | Adaptador PEFT en precision original; existe una variante MLX 8-bit publicada por el autor |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | PEFT adapter (safetensors), 3,4 MB; variantes merged 16-bit y MLX 8-bit publicadas aparte |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.2 1B, un transformer decoder-only con atencion causal estandar. El LoRA tiene rango 8, alpha 16, dropout 0 y 851.968 parametros entrenables, dirigidos exclusivamente a las matrices q_proj y v_proj. El modelo base fijado es la revision 9535bd9b1d1dea6acafbdc4813b728796aeb28da de unsloth/Llama-3.2-1B, una copia sin cuantizar del checkpoint original de Meta.

El entrenamiento uso minimum-risk training con backend PyTorch CUDA sobre 28.050 grupos candidatos obtenidos de reproducciones completas de conversaciones publicas normalizadas y convertidas en flujos de teclas sinteticos. Los errores simulados incluyen sustituciones adyacentes, omisiones, repeticiones, intercambios y espacios perdidos. La funcion de perdida combina el error esperado a nivel de frase y de palabra, un termino KL para proteger las entradas limpias correctas y un termino pequeno de verosimilitud del objetivo. Se selecciono la epoca 3 usando 272 grupos de validacion limpios y ruidosos. Los objetivos de entrenamiento que coincidian con objetivos de validacion y test tras normalizar mayusculas fueron excluidos. No se recogieron pulsaciones reales ni mensajes privados.

## Capacidades

- Puntuacion de candidatos de texto en ingles para un teclado con mapeo de columnas a fila home (Naimer Keyboard).
- Evaluacion de lecturas alternativas generadas por un decodificador externo, que ordena las hipotesis segun la puntuacion del modelo.
- Manejo de texto con errores tipicos de tecleo: sustituciones adyacentes, omisiones, repeticiones, intercambios y espacios perdidos.
- Procesamiento de prefijos en vivo: el modelo re-puntua el prefijo visible completo en cada espacio observado.
- No soporta instrucciones de chat ni conversion directa de pulsaciones a texto por si solo.
- No dispone de tool calling, function calling, modo agente ni capacidades multimodales.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Correccion de texto en teclados alternativos: el adaptador puntua las lecturas candidatas que genera el decodificador de Naimer Keyboard y permite seleccionar la hipotesis mas probable para cada flujo de teclas, reduciendo el error de palabra frente al modelo base.
- Autocompletado y sugerencias en tiempo real: al re-puntuar el prefijo visible en cada espacio, el modelo puede integrarse en un pipeline de sugerencias que actualiza la lectura conforme el usuario escribe.
- Investigacion sobre minimum-risk training: el adaptador sirve como referencia reproducible para estudiar funciones de perdida que combinan error de frase, error de palabra y regularizacion KL en tareas de correccion de texto.
- Evaluacion de robustez frente a ruido de tecleo: el conjunto de errores simulados (sustituciones, omisiones, repeticiones, intercambios, espacios perdidos) permite disenar pruebas controladas de correccion ortografica y de reconstruccion de espacios.
- Prototipos de accesibilidad: un teclado con mapeo reducido a fila home puede beneficiarse de un modelo de scoring ligero que desambigue lecturas ambiguas en ingles.
- Base para adaptaciones a otros idiomas o dominios: el enfoque LoRA de bajo rango sobre q_proj y v_proj es reutilizable para reentrenar el scoring en otros idiomas o vocabularios, siempre que se respete la licencia.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a Naimer v1.0.8 en un Apple M2 Pro, con beam width 16, peso del modelo de lenguaje 0,933, ajustes de deslizamiento sin cambios y cuantizacion MLX 8-bit en grupos de 64. Se evaluaron las mismas 118 conversaciones publicas retenidas y flujos sinteticos de tecleo en fila home con 580 errores simulados sobre 285 de 495 mensajes.

| Metrica | Llama 3.2 1B Base original | LoRA directo, fusionado y cuantizado |
|---|---:|---:|
| Mensajes exactos con ruido | 414 / 495 | 429 / 495 |
| Ediciones de palabra con ruido / 5.277 palabras | 108 | 84 |
| Precision de palabra con ruido | 97,95% | 98,41% |
| Mensajes exactos limpios | 458 / 495 | 459 / 495 |
| Precision de palabra en prefijo en vivo | 98,21% | 98,54% |
| Palabras previamente correctas convertidas en incorrectas | 24 | 14 |

La reduccion relativa del error de palabra fue del 22,2%. El intervalo bootstrap pareado del 95% para la mejora en mensajes exactos fue de +0,61 a +5,47 puntos porcentuales, remuestreando conversaciones completas dentro de cada dominio. Una repeticion de cada tecla simulada en un subconjunto de 116 mensajes coincidio con las salidas finales basadas en limites para ambos modelos. En una simulacion con mas ruido, el modelo ajustado aumento las revisiones daninas de 26 a 29.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 3,4 MB y se aplica sobre Llama 3.2 1B, cuyo peso en 16 bits ronda los 2,5 GB y en 8 bits alrededor de 1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base en 8 bits; el autor reporta pruebas en un Apple M2 Pro con MLX 8-bit.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores con cuantizacion de 8 bits o inferior.
- Opciones de despliegue: transformers + peft para inferencia estandar; ruta de conversion MLX para propietarios del checkpoint sin cuantizar exacto; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el benchmark reporta metricas de precision, no de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Naimer-LoRA | Adaptador LoRA de 851.968 parametros sobre 1B | No disponible | Scoring para teclado Naimer | llama3.2 | Hugging Face (adaptador, merged 16-bit y MLX 8-bit) |
| Llama 3.2 1B Base | 1.240 millones | No disponible en la informacion | Modelo base de proposito general | llama3.2 | Hugging Face (meta-llama) |
| Llama-3.2-1B-Naimer (merged 16-bit) | 1.240 millones | No disponible | Mismo scoring, pesos fusionados | llama3.2 | Hugging Face (fermm92) |
| Llama-3.2-1B-Naimer-MLX-8bit | 1.240 millones cuantizados a 8 bits | No disponible | Mismo scoring, formato MLX | llama3.2 | Hugging Face (fermm92) |

No se dispone de comparativas con otros modelos de scoring para teclados en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no sigue instrucciones de chat ni convierte pulsaciones en texto por si solo; requiere un decodificador externo que genere y ordene candidatos.
- Los resultados describen entradas simuladas en ingles, no una prueba con usuarios reales ni una reproduccion del test de 600 mensajes del autor original.
- El rendimiento puede variar segun el entorno de ejecucion, el dispositivo, el contexto, las faltas de ortografia y el vocabulario personal.
- En simulaciones con mas ruido, el modelo ajustado aumento las revisiones daninas de 26 a 29, por lo que pueden aparecer sugerencias incorrectas y reescrituras inesperadas.
- La inferencia PEFT estandar puede diferir ligeramente de la fusion MLX.
- Los datos de entrenamiento incluyen EmpatheticDialogues (CC BY-NC 4.0) y Taskmaster-1 (CC BY 4.0); no se distribuye ningun dataset en el repositorio.
- El lanzamiento esta destinado a investigacion no comercial; la idoneidad comercial no ha sido establecida.
- La licencia llama3.2 impone restricciones de uso adicionales que deben revisarse antes de cualquier despliegue.
- Solo soporta ingles.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni comportamiento fuera del dominio de scoring de teclado.

## Enlaces

- Adaptador PEFT: https://huggingface.co/fermm92/Llama-3.2-1B-Naimer-LoRA
- Variante MLX 8-bit: https://huggingface.co/fermm92/Llama-3.2-1B-Naimer-MLX-8bit
- Variante fusionada 16-bit: https://huggingface.co/fermm92/Llama-3.2-1B-Naimer
- Modelo base (snapshot fijado): https://huggingface.co/unsloth/Llama-3.2-1B/tree/9535bd9b1d1dea6acafbdc4813b728796aeb28da
- Llama 3.2 1B original: https://huggingface.co/meta-llama/Llama-3.2-1B
- Naimer Keyboard: https://github.com/jackn11/naimer-keyboard
- Fork con ruta de conversion MLX: https://github.com/fermumen/naimer-keyboard
- Licencia de Naimer Keyboard: https://github.com/jackn11/naimer-keyboard/blob/main/LICENSE
- EmpatheticDialogues: https://github.com/facebookresearch/EmpatheticDialogues
- Taskmaster-1: https://github.com/google-research-datasets/Taskmaster/tree/master/TM-1-2019
- Checksums del adaptador: https://huggingface.co/fermm92/Llama-3.2-1B-Naimer-LoRA/blob/main/SHA256SUMS
