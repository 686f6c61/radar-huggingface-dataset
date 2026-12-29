# highdrama/Telun-Japanese-Translator-PLaMo-3-0.8B

## Resumen
Telun-Japanese-Translator-PLaMo-3-0.8B es un ajuste fino no oficial del modelo PLaMo 3 Translate 0.8B de Preferred Networks, desarrollado por highdrama, que traduce en ambos sentidos entre japones y telun, un idioma construido (conlang) aparentemente creado para una narrativa de fantasia o videojuego. El problema que resuelve es de nicho: integrar en un juego o aplicación la traducción entre japones y un idioma inventado cuya gramática, vocabulario y escritura propios no estan cubiertos por modelos generalistas. Su relevancia es limitada al proyecto concreto para el que fue entrenado, pero resulta interesante como ejemplo de ajuste fino ligero sobre una base pequeña de propósito específico.

El modelo tiene aproximadamente 890 millones de parametros, hereda la arquitectura, contexto y capacidades de la base PLaMo 3 Translate 0.8B (cuyos detalles concretos no estan disponibles en la ficha), y se distribuye en dos formatos: un adaptador LoRA y un GGUF cuantizado a Q8_0 de unos 949 MB. Según el autor, el modelo debe usarse siempre a través de los scripts de soporte incluidos en el repositorio de herramientas, no directamente, porque requieren normalización previa y posterior del texto. Se midio un 12,0% de errores claros en 3.695 frases en traducción ida y vuelta según una evaluación laxa con otro LLM.

La licencia es la PLaMo Community License, no original de Preferred Networks pero con restricciones propias que hay que revisar antes de cualquier uso comercial. El modelo se publico en diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla; heredada de PLaMo 3 Translate 0.8B) |
| Parámetros totales | 890.344.960 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q8_0; LoRA safetensors (fp16) |
| Idiomas soportados | japones (ja) y telun; etiqueta oficial de idioma: ja |
| Licencia | PLaMo Community License (plamo-community-license) |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q8_0) |
| Modelo base | pfnet/plamo-3-translate-0.8b |
| Pipeline | translation |
| Tamaño del repositorio | 1,1 GB |
| Tamaño del GGUF Q8_0 | aproximadamente 949 MB |
| Tamaño del adaptador LoRA | aproximadamente 119 MB |

## Arquitectura y entrenamiento
El modelo es un ajuste fino deparametros adicionales sobre PLaMo 3 Translate 0.8B, un modelo de traducción de 0,8 mil millones de parametros de Preferred Networks. El autor no documenta en detalle la arquitectura del modelo base (según la información disponible es un transformer, pero no se confirman capas, dimensiones ni mecanismos de atención). Tampoco se indica el numero de tokens de entrenamiento, la composición del dataset ni si se aplico RLHF o DPO.

Lo destacable del proceso es el formato del ajuste: se publica un adaptador LoRA (matrices LoRA y dos embeddings que codifican la dirección de traducción) que se suma al modelo base en tiempo de ejecución, junto con un GGUF ya fusionado y cuantizado a 8 bits. El modelo espera un preprocesado específico del texto (normalización de expresiones, reescritura de nombres propios y segmentación del telun con espacios entre caracteres y separadores `|` por palabra) que implementan los scripts `translate.py` y `telun_gguf.py`, por lo que llamar al modelo sin estos no funciona. No se menciona decodificación especulativa ni otras optimizaciones técnicas.

## Capacidades
- Traducción bidireccional japones-telun y telun-japones mediante los scripts incluidos.
- Modo conversacional de chat, ya que la herramienta envia peticiones con formato de chat (system message `tl2ja` para la dirección telun-japones).
- Control de tono de la salida japonesa (variante cortés con `tone="polite"`).
- Reconocimiento automático de la dirección de traducción en el script `telun_gguf.py` según los caracteres del texto.
- Generación del telun en formato segmentado (caracteres separados por espacio y palabras separadas por `|`).
- Las capacidades específicas del base como tool calling, agentes, razonamiento multi-paso o matemáticas no estan documentadas para este ajuste y probablemente se degradan al ser un fine-tune de traducción; no disponible.
- Inclusion en el repositorio de tres tipografias CC0 para la escritura ficticia del idioma y de un dataset con gramática y diccionario del conlang.

## Casos de uso
- Integración de diálogos en videojuegos: el modelo pequeño (949 MB en Q8_0) se puede ejecutar en local en una estación de trabajo o incluso en un dispositivo con GPU modesta, traduciendo los textos del juego desde japones a telun para mostrar al jugador el idioma del mundo ficticio.
- Traducción en tiempo real de texto de guion: para flujos editoriales de un videojuego, se puede usar el modelo en modo servidor con `llama-server` y la herramienta Python para convertir de forma masiva las líneas del guion japones al telun.
- Herramientas de traducción para jugadores: al no requerir GPU de gran tamaño, se puede empaquetar en una utilidad de escritorio que permita a los usuarios convertir frases entre japones y telun.
- Retroalimentación por ida y vuelta para control de calidad: el par bidireccional permite traducir una frase y volver a traducirla para detectar incoherencias, como la tasa de error del 12,0% reportada en 3.695 frases.
- Pruebas de coherencia sintactica para investigadores de lenguas construidas: dado que el telun tiene marcas aspectuales y epistémicas en la vocal del verbo, el modelo sirve para estudios de gramaticalidad en textos generados.
- Integración en pipelines de documentación o localización interna: como el adaptador LoRA pesa unos 119 MB, se puede versionar sin acoplar el modelo base y aplicar la traducción desde Python con `translate.py` en procesos por lotes.
- Demo o prototipo de chat multilingüe: el script `telun_gguf.py` y el servidor llama.cpp permiten exponer un endpoint de traducción dentro de una aplicación más amplia, con la dirección detectada automáticamente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar en la información disponible. El autor aporta una evaluación propia de traducción ida y vuelta con un LLM como juez laxo:

| Métrica | Telun 0.8B | Telun 2B (comparación del autor) |
|---|---|---|
| Frases evaluadas (ida y vuelta ja-tl-ja) | 3.695 | no disponible |
| Tasa de errores claros | 12,0% | 7,7% |
| Tamaño GGUF Q8 | aprox. 949 MB | aprox. 3,1 GB |
| Tamaño LoRA | aprox. 119 MB | aprox. 296 MB |
| Construcciones causativas-pasivas | error aproximado en 1 de cada 4 frases (también en 2B) | no disponible |

## Requisitos de hardware
- VRAM estimada para inferencia: con el GGUF Q8_0 de unos 949 MB, el modelo cabe comodamente en GPUs con 6-8 GB de VRAM dejando margen para el contexto; en CPU con llama.cpp es ejecutable con pocos GB de RAM disponibles.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100; cualquier GPU consumer desde 8 GB en adelante mantiene el modelo completamente en memoria. El modelo tambien puede correr solo en CPU con latencias mayores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con 8 GB o más, y posiblemente en modelos de 6 GB con cuantizaciones inferiores aunque solo se distribuye Q8_0.
- Opciones de despliegue: llama.cpp con `llama-server` (flag `-ngl 99` para GPU) y la herramienta `telun_gguf.py`, el script `telun_gguf.py` como cliente Python; o PyTorch/transformers/safetensors con el adaptador LoRA usando `translate.py`. No se mencionan vLLM, TGI ni Ollama en la documentación del modelo.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Versión mínima de llama.cpp: b13494 o superior (según el autor).
- Requiere Python 3 y las herramientas del repositorio `highdrama/telun` para que la inferencia sea útil.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Telun-Japanese-Translator-PLaMo-3-0.8B | 890 M | no disponible | 12,0% errores claros (ida y vuelta, juez laxo) | PLaMo Community License | GGUF Q8_0 y LoRA |
| Telun-Japanese-Translator-PLaMo-3-2B | no disponible (2B) | no disponible | 7,7% errores claros (ida y vuelta, juez laxo) | PLaMo Community License | GGUF Q8_0 y LoRA |
| PLaMo 3 Translate 0.8B (base) | 0.8B | no disponible | no disponible | PLaMo Community License | Hugging Face (pfnet/plamo-3-translate-0.8b) |
| Modelos de traducción general japones-inglés (no disponibles en la información) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con la variante 2B del mismo proyecto: la 0.8B renuncia a unos 4,3 puntos de tasa de error clara a cambio de un tamaño de GGUF Q8 de unos 949 MB frente a unos 3,1 GB y un adaptador LoRA de 119 MB frente a 296 MB. El modelo base PLaMo 3 Translate 0.8B no traduce telun.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados, pero el idioma telun y sus datos son construidos por el autor, por lo que la calidad depende de la cobertura del corpus y del diccionario propios.
- Riesgo de alucinación: no evaluado de forma independiente. La tasa de errores claros del 12,0% con un juez LLM laxo sugiere que puede generar traducciones sintácticamente plausibles pero incorrectas en estructuras complejas.
- Estructuras débiles: el autor señala dificultades específicas con las construcciones causativas-pasivas (〜させられる), con error aproximado en una de cada cuatro frases incluso en la versión 2B, y con la asignación de procedencia en oraciones del tipo "oí de la gente del pueblo que...".
- Dependencia de herramientas: llamar al modelo sin `translate.py` o `telun_gguf.py` produce traducciones incorrectas porque se omite la normalización, la reescritura de nombres propios y la segmentación del telun. Esto limita el uso con otros servidores o wrappers que no repliquen ese preprocesado.
- Contexto e idiomas: solo japones y telun; no se especifica contexto máximo. Nombres propios en katakana se transliteran foneticamente y pueden generar grafías inesperadas.
- Licencia: PLaMo Community License (revisión de 17 de noviembre de 2026), no es una licencia permisiva tipo MIT o Apache; hay que revisar sus condiciones antes de uso comercial. El proyecto es no oficial y no cuenta con el respaldo de Preferred Networks.
- Producción: el modelo tiene fecha reciente (diciembre de 2026) y cero descargas y likes registrados; no hay evidencia de uso en producción, ni benchmarks externos, ni garantias de soporte.
- Dependencia de la versión de llama.cpp: requiere una versión compatible con PLaMo 3 (b13494 o posterior), lo que restringe entornos antiguos.
- Archivos de soporte: la documentación remite a un dataset externo (`highdrama/telun`) para scripts, diccionario y tipografias; sin el, el modelo publicado es poco utilizable.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/highdrama/Telun-Japanese-Translator-PLaMo-3-0.8B
- Variante 2B del mismo proyecto: https://huggingface.co/highdrama/Telun-Japanese-Translator-PLaMo-3-2B
- Dataset con diccionario y herramientas: https://huggingface.co/datasets/highdrama/telun
- Página de explicación del idioma y del proyecto: https://telun.highdrama.net
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Licencia PLaMo Community License: https://plamo.preferredai.jp/info/plamo-community-license-ja
