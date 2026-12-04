# datmt24/tiny-voca-vi

## Resumen

TinyVoca-Vi es un modelo de síntesis de voz (text-to-speech) en vietnamita desarrollado por el usuario datmt24, diseñado para ejecutarse íntegramente en el navegador del cliente mediante ONNX Runtime Web con WASM SIMD en modo monohilo. Con solo 4,77 millones de parámetros y un peso de 12,39 MB en compresión Brotli, el modelo prioriza la eficiencia extrema y la ausencia de dependencias de backend frente a la calidad de voces de gran escala. La versión actual documentada es la v0.2.2.

El modelo genera audio mono a 24 kHz e incorpora tres voces femeninas del norte de Vietnam (Quỳnh Anh, Trúc Ly y Mai Anh) en un único fichero ONNX, conmutables mediante un parámetro `voice_id` sin recargar la sesión de inferencia. La arquitectura combina un front-end determinista de grafema a fonema (G2P) de unos 15 KB gzip para vietnamita septentrional con un cabezal vocoder denominado HN-Vocos, que elimina el eco de sala presente en versiones anteriores y suprime clics de fin de clip mediante una máscara espectral de DC y Nyquist nula.

Su relevancia radica en el nicho de TTS ligero, offline y sin servidor: permite añadir locución vietnamita a aplicaciones web estáticas, extensiones o entornos con conectividad intermitente sin coste de infraestructura. La licencia Apache 2.0 facilita su integración comercial, aunque el alcance lingüístico se limita al vietnamita y la calidad queda por debajo de sistemas neuronales de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con cabezal vocoder HN-Vocos (voicing-gated pitch-locked), exportado a ONNX; front-end G2P determinista basado en reglas |
| Parametros totales | 4,77 M (v0.2.x); 4,66 M (v0.1 1024); 4,55 M (v0.1 512) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | FP16 (ficheros ONNX publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | vietnamita (vi); lectura de palabras inglesas mediante léxico CMUdict (~39.000 entradas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP16) y checkpoints PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo es un sistema TTS de dos etapas: un front-end textual y un backend neuronal exportado a ONNX. El front-end incluye un G2P determinista basado en reglas para vietnamita septentrional (`web/g2p.js` y `src/tiny_voca_vi/g2p.py`, ~15 KB gzip) y un léxico inglés derivado de CMUdict (`web/en_lexicon.js`, ~250 KB gzip) que permite respellar palabras extranjeras con patrones de acentuación aproximados. El backend incorpora el cabezal HN-Vocos con control de voicing y fase bloqueada, que elimina el eco de sala de la v0.1 y mantiene fricativas `r/s/x` sin estática.

El entrenamiento se realizó sobre datos de voz vietnamita: la versión v0.2 se afinó durante 8.000 pasos y el checkpoint base v0.2 se entrenó 26.000 pasos sobre 12,11 horas de audio limpio; la v0.2.1 añadió un ajuste fino sobre 0,8 horas de habla rica en el fonema `p` para corregir su escasez (la voz Quỳnh Anh tenía solo 6 ataques de `p` en los datos de la v0.2). La v0.2.2 no reentrena pesos: reutiliza los de la v0.2.1 y añade una entrada `stress` en el grafo ONNX que aplica desplazamientos por token de duración, tono y energía, preservando el audio idéntico en texto vietnamita sin palabras extranjeras (diferencia máxima 0 en 60 frases y 3 voces). No se documenta el uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz en vietnamita septentrional con tres voces femeninas conmutables en un solo fichero ONNX (`voice_id` 0, 1 y 2).
- Generación de audio mono a 24 kHz con pausas controladas por puntuación (coma 160 ms, punto interior 300 ms, escaladas por `pause` y `speed`).
- Lectura de abreviaturas, monedas, unidades, horas, iniciales y rangos numéricos mediante el front-end textual.
- Pronunciación de palabras y nombres ingleses con acentuación aproximada usando el léxico CMUdict (~39.000 entradas).
- Control de velocidad y de pausas mediante parámetros de entrada en el grafo.
- Inferencia 100% en cliente mediante ONNX Runtime Web (WASM SIMD) en un solo hilo, sin backend ni Python en tiempo de ejecución, con funcionamiento offline tras la primera carga.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente de síntesis de voz.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Locución en aplicaciones web estáticas: integración del fichero ONNX y del G2P en una página con ONNX Runtime Web permite leer contenido vietnamita sin servidor, con un peso de 12,39 MB Brotli y funcionamiento offline tras la primera carga.
- Extensiones de navegador y PWA: el modelo cabe en el almacenamiento local y puede generar voz para notificaciones o lectura de artículos en vietnamita sin depender de APIs externas.
- Sistemas con conectividad intermitente o air-gapped: al no requerir backend, resulta adecuado para entornos de campo, kioscos o dispositivos con red limitada donde la latencia de red es inaceptable.
- Prototipado rápido de interfaces de voz: el Space y la demo de GitHub Pages permiten evaluar tres timbres (narración, joven expresiva, locutora de noticias) antes de integrar el modelo en un producto.
- Accesibilidad en sitios vietnamitas: lectura en voz alta de contenido para usuarios con discapacidad visual en páginas que no pueden asumir costes de infraestructura TTS en la nube.
- Aplicaciones educativas de idiomas: la lectura con acentuación aproximada de palabras inglesas y el control de velocidad permiten crear ejercicios de pronunciación y dictado con pausas configurables.
- Demos y pruebas de concepto de TTS en el navegador: el RTF nativo de 0,0123 (~80× tiempo real) y el tamaño reducido facilitan la inclusión en charlas técnicas o comparativas de eficiencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| RTF nativo monohilo (v0.2.2) | 0,0123 (~80× tiempo real) |
| RTF nativo monohilo (v0.2.1) | 0,0125 (~80× tiempo real) |
| RTF nativo monohilo (v0.1 1024) | 0,0098 (~102× tiempo real) |
| RTF nativo monohilo (v0.1 512) | 0,0086 (~116× tiempo real) |
| CER voz Quỳnh Anh (v0.2.1) | 0,09% |
| CER voz Quỳnh Anh (v0.2) | 0,16% |
| CER voz Mai Anh (v0.1 1024) | 0,00% |
| Precisión de tonos en pares mínimos (48 palabras, v0.2.1) | Quỳnh Anh 79,2%; Trúc Ly 91,7%; Mai Anh 75,0% |
| Precisión de tonos prueba ampliada (v0.2.1) | 86,6% / 84,0% / 79,5% |
| Precisión de tonos en pares mínimos (48 palabras, v0.2) | Quỳnh Anh 87,5%; Trúc Ly 85,4%; Mai Anh 77,1% |
| Reconocimiento del fonema `p` (v0.2.1, frases retenidas) | Quỳnh Anh 85% (antes 28%); Mai Anh 81% (antes 41%); Trúc Ly 87% (antes 61%) |
| Palabras inglesas reconocidas con acentuación (400 palabras, v0.2.2) | 145–148 por voz (frente a 113–131 sin stress) |
| Palabras inglesas reconocidas (300 palabras, Quỳnh Anh, v0.2.2) | 82 (frente a 49 en lecturas previas) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo ONNX FP16 pesa 14,33 MB en bruto y 12,39 MB en Brotli, por lo que la huella en memoria es mínima.
- GPU recomendadas: no requiere GPU; está diseñado para CPU mediante WASM SIMD en un solo hilo. Cualquier GPU moderna (A100, H100, RTX 4090) puede ejecutarlo, pero no es el objetivo del diseño.
- Cabe en cualquier GPU de consumo e incluso en navegadores de gama baja, ya que la inferencia se realiza en el cliente sin aceleración dedicada.
- Opciones de despliegue: ONNX Runtime Web (WASM SIMD) en navegador; los ficheros ONNX también pueden ejecutarse con ONNX Runtime en Python u otros entornos compatibles. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: RTF nativo de 0,0123 (~80× tiempo real) en monohilo para la v0.2.2; la latencia real en navegador dependerá del dispositivo y del tamaño del texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / idioma | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| TinyVoca-Vi v0.2.2 | 4,77 M | vietnamita | Apache 2.0 | ONNX en navegador (WASM) | 3 voces, 24 kHz, 12,39 MB Brotli |
| Piper (voces vietnamitas) | no disponible | vietnamita | MIT (segun proyecto) | ONNX / CPU | Orientado a dispositivos locales, sin demo web integrada documentada |
| VITS / MMS-TTS vietnamita | no disponible | vietnamita | no disponible | PyTorch / ONNX | Mayor tamaño típico, requiere backend o runtime más pesado |
| Coqui TTS (voces vietnamitas) | no disponible | vietnamita | no disponible | Python | Dependencia de Python en tiempo de ejecución |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre vietnamita septentrional; no se documentan otras variantes dialectales ni idiomas adicionales.
- Los grupos consonánticos ingleses (`cl-`, `st-`) rara vez se reconocen porque el modelo se entrenó solo con vietnamita; los nombres fuera del diccionario se leen por reglas de letras.
- Las frases largas sin puntuación no reciben pausas de respiración.
- La voz Trúc Ly presenta una tasa de error de palabras del 7–8% en frases generales en ambas versiones.
- La precisión de tonos en pares mínimos varía notablemente entre versiones y voces (75,0%–91,7% en la prueba de 48 palabras), lo que puede afectar a la inteligibilidad en contenido exigente.
- La entrada `stress` es obligatoria en el grafo ONNX de la v0.2.2; los usuarios directos de ONNX deben pasar `(1, 0, 0)` por token para replicar el comportamiento de la v0.2.1.
- Riesgo de alucinación no aplica en el sentido textual, pero sí de pronunciación incorrecta en palabras extranjeras y nombres propios.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías de calidad ni soporte del autor.
- El modelo no incluye capacidades de razonamiento, tool calling ni agentes; su uso está acotado a síntesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/datmt24/tiny-voca-vi
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/datmt24/tiny-voca-vi
- Demo en GitHub Pages: https://datmt.github.io/tiny-voca-vi/
- Repositorio de código, G2P y scripts de entrenamiento: https://github.com/datmt/tiny-voca-vi
