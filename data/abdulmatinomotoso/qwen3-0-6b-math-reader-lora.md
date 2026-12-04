# abdulmatinomotoso/qwen3-0.6b-math-reader-lora

## Resumen

Qwen3-0.6B Math Reader es un adaptador LoRA sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por el grupo 8 del curso 04-655 (AI for Engineers) de CMU-Africa, formado por Abdulmatin Omotoso, Lynne Chepkwony, Sumba Mabumba, David Nyamutale y Gentille Uwera. El adaptador convierte una expresion matematica escrita en una lectura hablada en ingles que no puede confundirse con otra expresion distinta, resolviendo el problema de la ambiguedad de agrupacion en la sintesis de voz. Por ejemplo, distingue entre `1/(x+2)` ("one over the quantity x plus two") y `1/x + 2` ("one over x, plus two").

El modelo es el paso intermedio de un pipeline de text-to-speech para estudiantes ciegos o con baja vision: la expresion escrita se parsea a un arbol sintactico, este adaptador genera la lectura con marcas de agrupacion y finalmente Kokoro-82M sintetiza la voz. La innovacion principal es el uso de la palabra "the quantity" para abrir grupos y de comas para cerrarlos, que el paso de sintesis convierte en silencios de 300 ms.

El adaptador tiene 10,1 millones de parametros entrenables (1,7% del total de 606 millones del modelo base) y se entrena sobre 1.479 expresiones del dataset MathBridge. Es un modelo muy especializado, de ambito escolar y solo en ingles, pensado para integrarse con un verificador que valide cada lectura antes de sintetizarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre proyecciones q, k, v, o, gate, up y down |
| Parametros totales | 606 millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre el modelo Qwen3-0.6B, un transformer decoder-only. El LoRA se inserta en las proyecciones q, k, v, o, gate, up y down, con rango 16, alpha 32 y dropout 0,05. Se entrenan 10,1 millones de parametros (1,7% del total). El entrenamiento se realiza en bfloat16, con 3 epocas (se elige la mejor de las 3 sobre el conjunto de desarrollo), learning rate de 2e-4 con decaimiento coseno y 5% de warm-up, batch size de 16 (2 x 8 con acumulacion de gradientes), longitud maxima de 256 tokens, semilla 42 y la perdida calculada solo sobre la lectura (el prompt queda enmascarado). El entrenamiento completo tarda unos 5 minutos en un portatil Apple M5 Pro (MPS).

Los datos de entrenamiento son 1.479 expresiones procedentes del dataset MathBridge (licencia MIT), extraidas de articulos de arXiv y libros de texto de codigo abierto, restringidas a notacion escolar: aritmetica y fracciones, potencias y raices cuadradas, funciones trigonometricas y logaritmicas (sin, cos, tan, log, ln) y ecuaciones. Mas de la mitad contienen un limite de agrupacion. Las lecturas objetivo fueron redactadas por GPT Sol (gpt-6.1-sol) usando la guia de estilo como prompt, y solo se conservaron aquellas que el verificador reconstruia exactamente al arbol de entrada (99,2% de aceptacion). El prompt de inferencia exige la expresion escrita y su arbol sintactico, con el modo de razonamiento desactivado (etiquetas think desactivadas).

## Capacidades

- Generacion de lecturas habladas en ingles de expresiones matematicas con marcas explicitas de agrupacion ("the quantity" y comas).
- Desambiguacion de agrupacion: distingue fracciones, exponentes, raices y funciones anidadas mediante pausas y palabras clave.
- Generacion de multiples candidatos: el pipeline genera 1 lectura greedy y 4 muestreadas a temperatura 0,7, y un verificador acepta la primera que reconstruye exactamente el arbol de entrada.
- Integracion con pipelines de text-to-speech: las comas de la salida se traducen en silencios de 300 ms en el paso de sintesis (Kokoro-82M).
- Cobertura de notacion escolar: aritmetica, fracciones, potencias, raices cuadradas, sin, cos, tan, log, ln y ecuaciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso mas alla de la generacion de la lectura.
- Capacidad multilingue limitada al ingles.
- No soporta vision ni audio de forma nativa; es un modelo de generacion de texto.

## Casos de uso

- Accesibilidad educativa para estudiantes ciegos o con baja vision: el adaptador convierte expresiones matematicas escritas en lecturas habladas inequivocas, que se sintetizan con Kokoro-82M para que el estudiante escuche la formula sin ambiguedad de agrupacion.
- Generacion de audiolibros y materiales de matematicas: se puede integrar en pipelines de produccion de contenido accesible para convertir libros de texto o apuntes en audio con lecturas controladas.
- Lectura asistida en plataformas de e-learning: el modelo permite que un tutor virtual lea en voz alta una formula introducida por el estudiante, usando el arbol del parser para garantizar la interpretacion correcta.
- Verificacion de expresiones en herramientas de edicion matematica: el pipeline puede usarse para comprobar que una formula introducida se lee de forma univoca, detectando ambiguedades antes de publicarla.
- Investigacion en interacciones voz-matematicas: sirve como componente de referencia para estudiar como se verbalizan agrupaciones en notacion escolar, con un conjunto de evaluacion reproducible.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador de 10,1 millones de parametros sobre un modelo de 606 millones, se puede ejecutar en portatiles y GPUs de consumo para pruebas de concepto de TTS matematico.
- Generacion de material de entrenamiento para sintesis de voz: las lecturas generadas pueden servir como corpus de texto para entrenar o ajustar modelos de TTS especializados en matematicas.

## Benchmarks y rendimiento

| Modelo | Todas (199) | Con agrupacion (106) | Sin agrupacion (93) |
|---|---|---|---|
| Qwen3-0.6B, zero-shot | 0,0% | 0,0% | 0,0% |
| Este adaptador, greedy | 93,0% | 92,5% | 93,5% |
| Este adaptador, cualquiera de 5 candidatos | 95,5% | 94,3% | 96,8% |

El conjunto de desarrollo son 199 expresiones reservadas de MathBridge, sin variantes cercanas de los elementos de entrenamiento. Una lectura se considera valida solo si el verificador la reconstruye exactamente a un arbol y ese arbol coincide con la entrada. El modelo base en zero-shot nunca produce una lectura: explica la expresion en Markdown. Esta previsto un estudio de escucha con personas sobre un conjunto de test separado de MathSpeech, cuyos resultados aun no se incluyen.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade unos 10,1 millones de parametros al modelo base de 606 millones; en bfloat16 el modelo base ocupa aproximadamente 1,2 GB, por lo que la inferencia completa cabe en GPUs de consumo con 4 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100. Tambien se ha entrenado en un Apple M5 Pro (MPS).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo.
- Opciones de despliegue: transformers con PEFT (como en el ejemplo de la model card), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, y vLLM o TGI si se fusiona el adaptador con el modelo base.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El entrenamiento completo tarda unos 5 minutos en un Apple M5 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B Math Reader (este adaptador) | 606 M (10,1 M entrenables) | no disponible | 93,0% greedy; 95,5% con 5 candidatos | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3-0.6B (base, zero-shot) | 606 M | no disponible | 0,0% en la tarea | Apache 2.0 | Hugging Face |
| Kokoro-82M | 82 M | no disponible | no aplica (es el paso de sintesis de voz, no de lectura) | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros adaptadores comparables para esta tarea especifica de lectura matematica sin ambiguedad.

## Limitaciones y advertencias

- Necesita verificador: aproximadamente 1 de cada 14 lecturas falla. Los fallos comunes son una coma ausente, un "the quantity" sobrante y elementos ruidosos del origen, como `50^o` (que significa grados) o `f(x)` leido como "f times x". Siempre hay que verificar la salida o usar un fallback basado en reglas.
- Notacion limitada: solo cubre notacion escolar. No maneja matrices, sumatorias, integrales, raices n-esimas ni otras bases de logaritmo. Las letras mayusculas se leen como "capital f".
- Solo ingles: la formulacion sigue la guia de estilo propia del proyecto, no los estandares ClearSpeak ni MathSpeak.
- Requiere el arbol del parser como entrada: no se entreno con LaTeX en bruto, por lo que no puede usarse directamente sobre formulas sin parsear.
- Riesgo de alucinacion: el modelo puede generar lecturas plausibles pero incorrectas que no reconstruyen el arbol de entrada; el verificador es obligatorio en produccion.
- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado sobre expresiones de articulos de arXiv y libros de texto, puede heredar la distribucion de notacion de esas fuentes.
- Restricciones de licencia: el adaptador es Apache 2.0 (igual que Qwen3) y MathBridge es MIT, por lo que el uso comercial esta permitido con las condiciones de ambas licencias.
- El estudio de escucha con personas aun no se ha publicado; los resultados de evaluacion son automaticos y basados en el verificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdulmatinomotoso/qwen3-0.6b-math-reader-lora
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo de sintesis de voz Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Dataset MathBridge: https://huggingface.co/datasets/Kyudan/MathBridge
