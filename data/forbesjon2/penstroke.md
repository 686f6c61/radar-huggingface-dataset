# forbesjon2/penstroke

## Resumen

Penstroke v2.3-large es un modelo pequeno (7,4 millones de parametros) desarrollado por el usuario forbesjon2 que genera escritura manual impresa en forma de trazos de boligrafo con temporalidad: secuencias ordenadas de puntos (x, y, t), levantamientos de lapiz y tiempos por punto, en lugar de imagenes raster. El modelo escribe un caracter cada vez imitando la mano de un escritor concreto, a partir de unas pocas muestras de ese escritor, y un codigo de maquetacion independiente coloca los caracteres y dibuja los trazos que los abarcan (barras de fraccion, barras de raiz, overlines).

Es relevante porque cubre un nicho poco atendido: la sintesis de escritura manual animada y trazable, no solo estatica. Soporta texto Unicode plano (`x² ≤ π`, `∀ε ∃δ`) y un subconjunto de LaTeX (`\frac`, `\sqrt[n]{}`, `^`, `_`, `\overline`), lo que lo hace util para pizarras digitales, aplicaciones de tutoria y plotters. Se entrena exclusivamente con datos de licencia abierta (CC BY 4.0 y MIT), de modo que los pesos pueden usarse comercialmente con atribucion.

La arquitectura es un Transformer causal pequeno (d_model 256, 6 capas, 8 cabezas) que recibe el caracter objetivo y un vector de estilo en cada posicion. La longitud de cada caracter se limita a aproximadamente el doble de su longitud habitual para ese escritor, garantizando que siempre termine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (d_model 256, 6 capas, 8 cabezas) sobre puntos de boligrafo de un caracter |
| Parametros totales | 7,4 M (modelo de caracter `hws-v2.3-large-final.safetensors`); incluye ademas `recognizer.safetensors` y `reader-broad.safetensors` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la longitud por caracter se limita a ~2x la habitual del escritor) |
| Tipos de cuantizacion | no disponible (solo safetensors) |
| Idiomas soportados | no disponible (el modelo opera sobre caracteres Unicode y un subconjunto de LaTeX, no sobre idiomas naturales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sin pickle) |

## Arquitectura y entrenamiento

El modelo es un Transformer causal que procesa, para cada caracter, la secuencia de puntos de boligrafo del caracter. En cada posicion recibe el caracter objetivo y un vector de estilo. El estilo proviene de un codificador que procesa unas pocas muestras del propio escritor de otros caracteres (3-8 en entrenamiento, 16 en inferencia), de modo que un escritor nuevo no requiere reentrenamiento. Por cada punto predice un estado de boligrafo (continuar, levantar, terminar) y una mezcla gaussiana de 20 componentes para el siguiente movimiento. La temporalidad no la produce el modelo: proviene de un modelo de velocidad ajustado a tiempos reales de boligrafo (lento en extremos de trazo y esquinas). La maquetacion coloca los caracteres con una regla de espaciado y dibuja trazos abarcantes al ancho medido de lo que cubren, con una ligera oscilacion de mano; superindices, subindices, fracciones vulgares, letras acentuadas y caracteres parecidos (Χ griega = X) se componen mediante maquetacion a partir de los caracteres del modelo.

Se entrena con 250.000 caracteres del split de entrenamiento (los escritores se dividen 80/10/10, nunca las muestras): UJI Pen Characters v2 (11.640 caracteres, 60 escritores, CC BY 4.0), Pendigits (10.992 digitos, 44 escritores, CC BY 4.0), PluColl (67.742 letras de palabras completas, 39 escritores, CC BY 4.0) y Omniglot (969 letras griegas y latinas minusculas, MIT). Ademas, caracteres construidos a partir de los trazos de esos escritores (superindices, operadores, algunos disenos de fuente Hershey para simbolos que nadie escribio), caracteres generados girando, reflejando y combinando sus trazos (por ejemplo, ∀ = A invertida, ÷ = ":" y "-"), y 116.266 caracteres que una version anterior del modelo escribio y un reconocedor independiente leyo bien.

## Capacidades

- Generacion de escritura manual impresa como trazos de boligrafo con temporalidad (puntos ordenados, levantamientos de lapiz y tiempos por punto).
- Imitacion de la mano de un escritor concreto a partir de unas pocas muestras (estilo seleccionable por identificador, por ejemplo `trn_UJI_W01`, `trn_UPV_W25`, `PD_tes_W03`).
- Soporte de texto Unicode plano (`x² ≤ π`, `∀ε ∃δ`) y de un subconjunto de LaTeX (`\frac`, `\sqrt[n]{}`, `^`, `_`, `\overline`).
- Composicion mediante maquetacion de superindices, subindices, fracciones vulgares, letras acentuadas y caracteres parecidos (Χ griega = X).
- Control de pulcritud (`neatness`, 0 a 1, por defecto 0,5) que intercambia variedad por orden.
- Reproducibilidad determinista: la misma tupla `(text, style, seed, neatness)` produce los mismos trazos.
- Generacion de animaciones de escritura (por ejemplo, GIF mediante `animate`).
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de vision o audio.

## Casos de uso

- Pizarras digitales y animacion de escritura en tiempo real: el modelo entrega trazos con tiempos por punto, de modo que una aplicacion puede reproducir la escritura como si ocurriera, con velocidad realista (lenta en extremos de trazo y esquinas).
- Aplicaciones de tutoria y educacion: permite mostrar al alumno como se traza un caracter o una formula paso a paso, en la mano de un escritor concreto, y con soporte de LaTeX para expresiones matematicas.
- Plotters y trazadores fisicos: las secuencias de puntos con estados de boligrafo (continuar, levantar, terminar) se traducen directamente en comandos de movimiento y levantamiento de lapiz.
- Generacion de apuntes y documentos con apariencia manuscrita: la maquetacion coloca caracteres con reglas de espaciado y trazos abarcantes (barras de fraccion, barras de raiz, overlines) para que la tinta parezca escrita y no compuesta con una fuente.
- Simulacion de escritura de un usuario concreto: el codificador de estilo construye el vector a partir de 16 muestras del escritor, sin reentrenamiento, util para personalizar la salida con muestras propias del usuario.
- Generacion de datos sinteticos de escritura manual: los trazos con temporalidad sirven para aumentar conjuntos de datos de reconocimiento de escritura online, con control de estilo y de pulcritud.
- Demostraciones y contenido interactivo: la funcion `animate` produce GIF de la escritura, adecuada para documentacion, blogs o materiales de formacion.

## Benchmarks y rendimiento

Resultados sobre los 6 escritores de letras del split de test (no vistos por el modelo ni por los reconocedores; 2 semillas, neatness 0,9). "Legible": el juez lee el caracter pretendido (los parecidos como o/O/0 cuentan como correctos); "broad": lectura del lector amplio. Grupos: core = digitos, a-z, A-Z, puntuacion; math = operadores, flechas, simbolos; sup/sub = superindices y subindices; Latin ext. = letras acentuadas y otros caracteres Latin-1.

| Modelo | chars legible | broad | core | math | sup/sub | Greek | Latin ext. | word letters read | words readable | math chars read |
|---|---|---|---|---|---|---|---|---|---|---|
| v2.3-large | 82,2 % | 83,2 % | 86,3 % | 89,7 % | 90,2 % | 77,6 % | 76,4 % | 85,9 % | 54,4 % | 92,9 % |
| Muestras reales (glyph bank) | 87,6 % | 87,1 % | 88,3 % | 93,6 % | 94,2 % | 94,6 % | 81,5 % | 83,3 % | 62,8 % | 92,9 % |

La fila "glyph bank" corresponde a muestras propias de los escritores y caracteres construidos a partir de sus trazos: es el techo de esta medida. El propio juez lee el 89 % de las muestras propias y construidas de los escritores de test. Los caracteres mas debiles (por debajo del 50 % en ambos lectores): μ Λ ∇ Ψ ψ Γ τ κ Φ y alrededor de una docena de letras acentuadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 7,4 M de parametros el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer reciente (por ejemplo, RTX 4090) es sobrada, aunque no se publican requisitos concretos.
- Cabe en GPU consumer: si, por el tamano del modelo (7,4 M de parametros), aunque no se especifican modelos concretos.
- Opciones de despliegue: el modelo requiere el codigo de GitHub (`github.com/forbesjon2/penStroke`) junto con los pesos safetensors; `src/weights.py` carga los pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. El modelo se posiciona en un nicho especifico (sintesis de escritura manual como trazos con temporalidad) y no se ofrecen alternativas de la misma categoria con datos para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo no escribe texto libre: genera un caracter cada vez y depende del codigo de maquetacion para colocar caracteres y dibujar trazos abarcantes; los pesos por si solos no son suficientes.
- Requiere el codigo del repositorio de GitHub y muestras de estilo del escritor; probado con Python 3.11.
- Los escritores del split de test (`tst_`) no se vieron en entrenamiento, pero el estilo debe seleccionarse entre escritores de los datos UJI Pen Characters o Pendigits.
- Caracteres mas debiles: μ Λ ∇ Ψ ψ Γ τ κ Φ y alrededor de una docena de letras acentuadas, con menos del 50 % de legibilidad en ambos lectores.
- La legibilidad global (82,2 %) queda por debajo del techo de muestras reales (87,6 %), y la lectura de palabras completas es del 54,4 % frente al 62,8 % del techo.
- La temporalidad proviene de un modelo de velocidad ajustado a tiempos reales, no del Transformer; no es una prediccion aprendida por el modelo.
- Licencia Apache 2.0: uso comercial permitido con atribucion; los datos de entrenamiento son CC BY 4.0 y MIT, por lo que la atribucion tambien aplica a las fuentes de datos.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en el sentido habitual (el modelo no genera lenguaje natural) ni limitaciones de idioma, ya que opera sobre caracteres y no sobre idiomas.
- No se publican datos de cuantizacion, latencia ni throughput, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/forbesjon2/penstroke
- Dataset: https://huggingface.co/datasets/forbesjon2/penstroke
- Codigo: https://github.com/forbesjon2/penStroke
- UJI Pen Characters v2: https://archive.ics.uci.edu/dataset/177/uji+pen+characters+version+2
- Pendigits: https://archive.ics.uci.edu/dataset/81/pen+based+recognition+of+handwritten+digits
- PluColl: https://zenodo.org/records/7894283
- Omniglot: https://github.com/brendenlake/omniglot
