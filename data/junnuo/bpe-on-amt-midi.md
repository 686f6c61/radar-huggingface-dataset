# Junnuo/BPE-on-AMT-MIDI

## Resumen

BPE-on-AMT-MIDI es un conjunto de modelos de generacion de musica simbolica (MIDI) condicionada por texto, desarrollado por Junnuo Wang (New York University) y Shih-Lun Wu (MIT). El trabajo propone aplicar byte-pair encoding (BPE) sobre la representacion de cinco tokens por nota del Anticipatory Music Transformer (AMT), de modo que cada token del modelo cubra mas informacion musical. El resultado es una generacion mas rapida y con mayor capacidad de cubrir piezas de formato largo sin agotar la ventana de contexto.

El modelo parte de SmolLM2-135M, un transformer decoder-only de 135 millones de parametros, y se afina para la tarea text-to-MIDI. El repositorio incluye tres variantes: `bpe/stage2` (entrenada con BPE, contexto de 2.048 tokens), `no_bpe/stage2` (misma configuracion sin BPE, como control) y `bpe_yarn` (la variante BPE extendida con YaRN y afinada sobre canciones completas, con contexto de 32.768 tokens).

La relevancia actual radica en que demuestra que un modelo muy pequeno puede generar piezas MIDI largas y coherentes si se comprime la representacion de entrada, reduciendo el coste computacional frente a alternativas de mayor tamano. Es un trabajo de investigacion publicado con codigo, blog, demo y muestras de audio, orientado a la comunidad de generacion musical simbolica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-135M) afinado para text-to-MIDI |
| Parametros totales | 135 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (`bpe/stage2`, `no_bpe/stage2`); 32.768 tokens (`bpe_yarn`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionado por texto en ingles segun los ejemplos de la model card) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de SmolLM2-135M, afinado para generar MIDI a partir de una descripcion textual. La representacion de notas sigue el esquema de cinco tokens por nota del Anticipatory Music Transformer (Thickstun et al., 2024), y la receta de entrenamiento sigue MIDI-LLM (Wu et al., 2026). La innovacion central es la aplicacion de byte-pair encoding sobre esa secuencia de tokens musicales, de forma que cada token generado abarca mas eventos musicales y se reduce la longitud efectiva de la secuencia.

La variante `bpe_yarn` extiende el contexto mediante YaRN hasta 32.768 tokens y se afina sobre canciones completas, lo que permite generar piezas de formato largo. El entrenamiento utiliza los conjuntos Lakh MIDI, MidiCaps, GigaMIDI y MusicPile, e incorpora la augmentacion por anticipacion del Anticipatory Music Transformer. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de musica simbolica en formato MIDI condicionada por una descripcion textual (caption-to-MIDI).
- Generacion de formato largo en la variante `bpe_yarn`, gracias a su contexto de 32.768 tokens.
- Control mediante el prompt de texto sobre instrumentacion, tonalidad, tempo y caracter de la pieza (por ejemplo, "A calm piano piece in C major with a slow tempo.").
- Generacion mas rapida y eficiente en tokens gracias a la compresion BPE de la representacion musical.
- Comparativa controlada BPE frente a no-BPE mediante las variantes `bpe/stage2` y `no_bpe/stage2`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible (la salida es MIDI simbolico, no audio).

## Casos de uso

- Prototipado musical rapido: un compositor describe con una frase el tipo de pieza que quiere y obtiene un MIDI editable en un DAW, lo que acelera la exploracion de ideas.
- Generacion de acompanamiento para produccion audiovisual: la variante `bpe_yarn` permite generar piezas de varios minutos con contexto de 32.768 tokens, adecuadas para bandas sonoras de video o juegos.
- Investigacion en generacion musical simbolica: las variantes BPE y no-BPE permiten estudiar de forma controlada el efecto de la compresion de tokens en la calidad y la velocidad de generacion.
- Educacion musical: generar ejemplos MIDI a partir de descripciones teoricas (tonalidad, tempo, instrumento) para ilustrar conceptos en clase.
- Generacion de datasets sinteticos de MIDI: producir grandes volumenes de piezas etiquetadas por caption para aumentar corpus de entrenamiento de otros modelos musicales.
- Demostracion e integracion en herramientas web: el modelo cabe en recursos modestos (135M de parametros) y puede servirse tras una interfaz ligera, como muestra la demo en vivo del proyecto.
- Experimentacion con modelos pequenos en entornos con GPU consumer: al ser un modelo de 135M, es viable para pruebas de concepto en hardware de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (135M de parametros), la inferencia en precision completa requiere del orden de unos pocos GB, y menos aun con cuantizacion, aunque no se aportan cifras oficiales.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer moderna deberia poder ejecutar el modelo.
- Cabe en GPU consumer: previsiblemente si, dado el reducido numero de parametros, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (libreria indicada en la model card); el repositorio proporciona un script `generate.py`. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La propuesta del trabajo es precisamente reducir el numero de tokens generados mediante BPE para acelerar la generacion, pero no se aportan cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BPE-on-AMT-MIDI (`bpe_yarn`) | 135M | 32.768 tokens | Text-to-MIDI | other | Hugging Face + codigo + demo |
| BPE-on-AMT-MIDI (`bpe/stage2`) | 135M | 2.048 tokens | Text-to-MIDI | other | Hugging Face + codigo |
| Anticipatory Music Transformer (Thickstun et al., 2024) | no disponible | no disponible | Generacion musical simbolica | no disponible | Referencia academica |
| MIDI-LLM (Wu et al., 2026) | no disponible | no disponible | Text-to-MIDI | no disponible | Referencia academica |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other": es necesario revisar los terminos exactos del repositorio antes de cualquier uso comercial.
- El modelo se entrena sobre Lakh MIDI, MidiCaps, GigaMIDI y MusicPile; la model card advierte de que deben comprobarse los terminos de esos datasets antes de usar el modelo.
- La salida es MIDI simbolico, no audio; se requiere sintesis posterior para escucharla.
- El modelo base es muy pequeno (135M), lo que limita la fidelidad al prompt y la coherencia musical en comparacion con modelos de mayor escala.
- Riesgo de sesgo hacia los estilos y generos presentes en los datasets de entrenamiento.
- No se documentan los idiomas soportados para los prompts; los ejemplos estan en ingles.
- Las variantes de 2.048 tokens no estan pensadas para piezas largas; solo `bpe_yarn` admite formato largo.
- No se han publicado benchmarks ni evaluaciones cuantitativas en la informacion disponible, por lo que la calidad debe validarse empiricamente.
- Riesgo de alucinacion o de generar MIDI mal formado en prompts ambiguos o fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Junnuo/BPE-on-AMT-MIDI
- Blog post: https://junnuo3.github.io/BPE-on-AMT-MIDI/blog/
- Demo en vivo: https://jw6641--bpeyarn-live-web.us-east.modal.run/
- Muestras de audio: https://junnuo3.github.io/BPE-on-AMT-MIDI/
- Codigo: https://github.com/Junnuo3/BPE-on-AMT-MIDI
