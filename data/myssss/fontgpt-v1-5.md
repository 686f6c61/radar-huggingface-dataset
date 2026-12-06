# myssss/fontgpt-v1.5

## Resumen

FontGPT v1.5 es un modelo autoregresivo de tipo decoder-only de 179,7 millones de parámetros especializado en la generación de contornos de glifos tipográficos. Lo desarrolla el usuario myssss (referenciado como tenzer0 en la model card) y resuelve un problema muy concreto: dado un TTF u OTF y unos pocos glifos de referencia, dibuja el resto de caracteres en el mismo estilo. No es un modelo de lenguaje general, sino un generador de geometría vectorial que emite contornos Bézier listos para exportarse a SVG o TTF.

La versión 1.5 introduce un tokenizador nativo nuevo, llamado outline2, que representa cada glifo como contornos de segmentos de línea y curvas cúbicas sobre una rejilla de 1/128 em, con nodos expresados como pasos relativos y los manejadores de curva codificados como ángulo más un bin de tensión. El vocabulario resultante es de 1.085 tokens y el modelo se entrenó sobre unos 1,7 mil millones de tokens repartidos en 12 bancos de datos.

Se trata de una release de pretrain rápida, según el propio autor, no un modelo pulido. Es relevante para quien trabaje en generación de fuentes, herramientas de diseño asistido o investigación en modelos generativos de geometría, porque demuestra que un transformer pequeño puede aproximar el estilo de una tipografía inédita a partir de cuatro glifos de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con SwiGLU, U-Net skips, attention gates y 3 tablas de value-embedding |
| Parametros totales | 179,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | bloque de 2.560 tokens (hasta 16 glifos de una misma fuente por secuencia) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, fichero .pt crudo) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; opera sobre glifos y caracteres Unicode) |
| Licencia | other |
| Formato de pesos | PyTorch (.pt), sin safetensors ni GGUF |
| Vocabulario | 1.085 tokens (tokenizador outline2) |
| Capas | 16 |
| Dimension de modelo | 768 |
| Cabezas de atencion | 12 query heads, 3 key/value heads (GQA) |
| Tamano del repo | 0,7 GB |
| Paso de entrenamiento | 12.050 (pesos crudos, no EMA) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas y anchura 768, con MLP SwiGLU, 12 cabezas de consulta y 3 cabezas de clave/valor (atención con grupos de consultas). Incorpora conexiones residuales tipo U-Net, compuertas de atención y tres tablas de embedding de valor, detalles que la model card enumera pero no explica en profundidad. La innovación central está en la tokenización: outline2 escribe un glifo como lo dibujaría un diseñador de tipos, con contornos que se cierran por construcción y curvas cúbicas reales, en lugar del recorrido de pluma de la versión 1.

El entrenamiento usó 12 bancos de datos y aproximadamente 1,7 mil millones de tokens, con una tasa de aprendizaje constante hasta el paso 9.800 y decaimiento lineal a cero durante 2.250 pasos adicionales; según el autor, ese cooldown aportó la mayor parte de la ganancia tardía. La pérdida final en test es de 1,694 nats por token sobre glifos retenidos de las fuentes de entrenamiento. No se menciona RLHF ni DPO. El decodificado por defecto es "median": toma el token más probable salvo en coordenadas y tensiones de curva, donde usa la mediana de la distribución, lo que mejora el dibujo sin coste adicional. También admite decodificado greedy y muestreo con temperatura.

## Capacidades

- Generación de contornos de glifos en estilo: dado un TTF/OTF y unos glifos de referencia, dibuja los caracteres solicitados con curvas Bézier.
- Lectura directa de fuentes TTF y OTF y escritura de SVG y TTF.
- Cierre garantizado de contornos: cada contorno de outline2 se cierra por construcción (corrige el fallo de contornos abiertos de v1).
- Condicionamiento por carácter: cada glifo de la secuencia se condiciona a su carácter Unicode.
- Procesamiento por lotes de hasta 16 glifos de una misma fuente por secuencia.
- Tres modos de decodificado deterministas o estocásticos (median, greedy, sampling con semilla).
- No soporta tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso; no es un modelo de lenguaje.
- Capacidades multilingües: no aplica en el sentido habitual; cubre los caracteres presentes en las fuentes de entrenamiento.

## Casos de uso

- Completar fuentes incompletas: a partir de un TTF con solo unos glifos dibujados, generar el resto del alfabeto en el mismo estilo y exportarlo como TTF para revisión posterior del diseñador.
- Prototipado rápido de tipografías: usar cuatro glifos de referencia para obtener borradores vectoriales de letras y acelerar la exploración de estilos antes del trabajo manual fino.
- Herramientas de diseño asistido: integrar el CLI o el código de `code/` en un plugin que genere glifos candidatos a partir de una fuente base seleccionada por el usuario.
- Investigación en generación de geometría vectorial: emplear outline2 y el modelo como línea base reproducible para experimentos de generación de contornos Bézier.
- Aumento de datos tipográficos: generar variantes de glifos para entrenar otros modelos o para pruebas de renderizado y métricas.
- Pruebas de pipelines de fuentes: producir SVG y TTF sintéticos para validar herramientas de conversión, validadores de contornos o sistemas de composición.
- Docencia sobre tipografía computacional: ilustrar cómo se codifica un glifo como secuencia de segmentos y manejadores de curva sobre una rejilla de 1/128 em.

## Benchmarks y rendimiento

Evaluación sobre 64 fuentes retenidas (familias nunca vistas en entrenamiento), 5.758 glifos, referencias H o a g, con IoU de forma estricto y sin alineación de posición.

| Configuracion | Shape IoU |
|---|---|
| v1.5, decode greedy | 0,500 |
| v1.5, decode median (por defecto) | 0,511 |
| v1.5, consenso de 8 muestras a temperatura 0,6 | 0,510 |
| Baseline: copiar la fuente de entrenamiento con mejores H o a g | 0,504 |
| v1 (referencia) greedy | 0,5216 |
| v1 RL (referencia) | 0,5497 |

En los 5.564 glifos que cubre el baseline de copia, greedy empata (0,505 frente a 0,504) y el decodificado median lo supera en 0,012. Re-decodificar con otro tamaño de lote mueve los números hasta 0,003. En FE64, solo 95 de 5.758 dibujos no terminan correctamente (v1: 290). Pérdida final en test: 1,694 nats por token. El autor advierte que las pérdidas en nats no son comparables entre v1 y v1.5 porque usan tokenizaciones y rejillas distintas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 179,7 M de parámetros en punto flotante, el modelo cabe holgadamente en GPUs de consumo, aunque la cifra exacta depende de la precisión y del tamaño de lote.
- GPU recomendadas: cualquier GPU con suficiente memoria para el modelo y el lote; el autor indica que en GPU es mucho más rápido que en CPU, sin dar cifras concretas.
- CPU: aproximadamente 15 a 25 segundos por glifo en 6 núcleos más la carga del modelo.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no se especifican modelos concretos.
- Despliegue: CLI propio `generate.py` (PyTorch), con opciones `--device cpu|cuda|auto`, `--batch`, `--max_tokens` (por defecto 900 por glifo) y `--decode`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: los glifos se decodifican juntos, por lo que listas más largas de `--glyphs` reducen el coste por glifo; no se publican cifras de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fontgpt v1.5 | 179,7 M | 2.560 tokens (16 glifos) | outline2, curvas cubicas | other | Hugging Face |
| fontgpt v1 | no disponible en la informacion | no disponible | recorrido de pluma | other | Hugging Face |
| fontgpt v1 RL | no disponible en la informacion | no disponible | recorrido de pluma con RL | other | Hugging Face |
| fontgpt v2 | no disponible en la informacion | no disponible | mejora sobre v1.5 segun el autor | other | Hugging Face |

No se dispone de datos de otros modelos de generación de glifos ajenos a esta familia en la información proporcionada.

## Limitaciones y advertencias

- Es una release de pretrain rápida, según el propio autor; no está pensada como producto pulido.
- Rendimiento inferior a v1 en FE64 con decodificado greedy (0,5003 frente a 0,5216); solo con median se acerca (0,5109).
- El baseline de copia de fuente queda prácticamente empatado en cobertura amplia, lo que limita el valor añadido en fuentes muy parecidas a las de entrenamiento.
- Los resultados varían hasta 0,003 según el tamaño de lote del decodificado, lo que exige fijar la configuración para comparaciones reproducibles.
- No es un modelo de lenguaje: no sirve para texto, código, razonamiento ni diálogo.
- Riesgo de alucinación geométrica: puede producir glifos con forma plausible pero incorrecta para caracteres poco representados.
- Sesgos de estilo derivados de la composición de los 12 bancos de datos de entrenamiento, no detallada en la model card.
- Licencia "other": no se especifican los términos de uso comercial; hay que consultar el repositorio antes de usarlo en producción.
- Idiomas y cobertura de caracteres no documentados; conviene probar con el alfabeto objetivo antes de integrarlo.
- Formato de pesos solo en .pt; no hay versiones GGUF ni safetensors, lo que complica el despliegue en algunos entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myssss/fontgpt-v1.5
- Versión anterior v1: https://huggingface.co/tenzer0/fontgpt-v1
- Versión v2: https://huggingface.co/tenzer0/fontgpt-v2
- Logo referenciado en la model card: https://huggingface.co/tenzer0/fontgpt-v1.5/resolve/main/assets/logo.png
