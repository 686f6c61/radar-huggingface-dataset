# enver/aynengine-qwen3-0.6b-mantiq

## Resumen

AynEngine Sovereign Qwen3-0.6B Mantiq es un modelo de lenguaje especializado en morfología del árabe clásico (*Sarf*) y lógica deductiva ghazaliana (*Mantiq al-Burhan*), desarrollado por el usuario enver a partir de Qwen/Qwen3-0.6B. Su propósito es doble: por un lado, servir como motor de análisis morfológico árabe con extracción de raíces léxicas; por otro, actuar como evaluador de argumentos lógicos, distinguiendo pruebas demostrativas válidas de falacias circulares o sofismas. Está pensado para despliegue en dispositivos de borde (móviles, Raspberry Pi, routers) gracias a su tamaño reducido.

El modelo parte de la arquitectura transformer densa de Qwen3-0.6B (605 millones de parámetros) y amplía el vocabulario de 151.936 a 160.807 tokens, añadiendo 9.057 raíces árabes clásicas, 48 paradigmas morfológicos y 33 marcadores epistémicos de lógica. Sobre esta base se aplica un currículo de dos etapas: ajuste supervisado (SFT) y optimización por preferencias (DPO) para reforzar el razonamiento demostrativo.

Su relevancia radica en la combinación poco habitual de lingüística árabe clásica con alineamiento lógico, empaquetada en un modelo que cuantiza a ~340 MB en 4-bit GGUF y funciona sin conexión. La licencia es académica y no estándar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-0.6B) |
| Parametros totales | 605.133.824 (~0,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat16, 4-bit GGUF (Q4_K_M mencionado) |
| Idiomas soportados | Arabe (ar), ingles (en) |
| Licencia | aynengine-uni-prishtina-academic (other) |
| Formato de pesos | safetensors; conversion a GGUF via llama.cpp |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 605 millones de parámetros construido sobre Qwen3-0.6B. La modificación arquitectónica principal es la expansión del vocabulario en 8.871 tokens especializados: 9.057 raíces del árabe clásico extraídas de diccionarios canónicos (*Lisan al-Arab*, *Kitab al-Ayn*), 48 paradigmas morfológicos (*wazn*) y 33 marcadores epistémicos de lógica (*mantiq*). El autor afirma una decodificación sin pérdida (roundtrip exacto del 100%) en la tokenización.

El entrenamiento sigue un currículo cognitivo de dos etapas inspirado en *Mi'yar al-Ilm* y *Al-Qistas al-Mustaqim* de Al-Ghazali. Primero, un ajuste supervisado (SFT) sobre silogismos categóricos válidos, definiciones (*Hadd*) y pruebas lógicas sólidas. Después, una fase de DPO con pares de preferencia contrastivos que penalizan sofismas, equivocaciones (*Ishtirak Lafzi*) y argumentos circulares (*Dawr Batil*). El autor reporta una confianza de preferencia del 96,08% hacia pruebas sólidas. No se especifican el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional en árabe e inglés.
- Análisis morfológico árabe: extracción de raíces léxicas y descomposición en paradigmas *Sarf*.
- Evaluación de argumentos lógicos: distinción entre prueba demostrativa (*Burhan*) y falacia (*Safsatah*).
- Razonamiento deductivo de tipo silogístico (categórico).
- Generación de código con integridad sintáctica verificada (AST de Python).
- Tokenización sin pérdida con etiquetas de raíz especializadas.
- Plantilla de chat compatible con el formato de Qwen3.
- Capacidad de ejecución en CPU y dispositivos de borde.

## Casos de uso

- Análisis morfológico de corpus árabes: el modelo descompone palabras en raíces y paradigmas, útil para pipelines de procesamiento de lenguaje natural árabe clásico y lexicografía digital.
- Evaluación automática de argumentos: verifica si una deducción constituye una prueba válida o incurre en falacia circular, aplicable en herramientas educativas de lógica.
- Enseñanza de árabe clásico: asistente offline que explica raíces, formas verbales y estructuras gramaticales en dispositivos de bajo coste.
- Despliegue en dispositivos de borde: con ~340 MB en 4-bit GGUF, puede ejecutarse en Raspberry Pi, routers OpenWrt o móviles Android para tareas de análisis lingüístico sin conexión.
- Filtrado de contenido lógico en foros o sistemas de mensajería: detección de razonamientos circulares o sofismas en textos árabes.
- Generación de código auxiliar: con verificación de sintaxis Python, puede apoyar tareas de scripting sencillas en entornos con recursos limitados.
- Investigación en alineamiento DPO: caso de estudio de cómo aplicar preferencias contrastivas a dominios especializados como la lógica clásica.

## Benchmarks y rendimiento

| Dominio de evaluacion | Metrica | Resultado |
|---|---|---|
| Extraccion de raices Sarf | Cobertura canonica (Lisan clean) | 84,21% precision (0,7 ms latencia) |
| Integridad del tokenizador | Roundtrip exacto | 100,0% exact match |
| Preferencia DPO Mantiq | Margen Burhan vs Safsatah | +3,2168 (96,08% confianza) |
| Integridad sintactica de codigo | AST de Python | 100,0% pass rate |
| MBPP (Google) | Tarea de interseccion de tuplas (#2 sanitizada) | 100,0% pass@1 (5,81 s) |
| Velocidad de generacion CPU | 16 hilos en x86_64 | 10,5 - 11,4 tokens/s |
| Huella de memoria | RAM activa en bfloat16 | 1,18 GB (cuantizable a ~340 MB) |

No se han publicado resultados en benchmarks estandar de razonamiento general (MMLU, GSM8K, HumanEval) en la informacion disponible. Los datos anteriores provienen de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: ~1,2 GB en bfloat16; ~340 MB en 4-bit GGUF.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en GTX 1050 Ti, RTX 3050, RTX 4060 y superiores; también en iGPU y CPU.
- Opciones de despliegue: transformers, llama.cpp (GGUF), text-generation-inference (tag endpoints_compatible), ONNX en Android.
- Latencia y throughput: 10,5-11,4 tokens/s en CPU x86_64 con 16 hilos; extracción de raíces en 0,7 ms según el autor.
- Plataformas objetivo declaradas: Android (Termux/Kotlin ONNX), Raspberry Pi 4/5, routers OpenWrt/Huawei, nodos P2P WyreNet.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| AynEngine-Qwen3-0.6B-Mantiq | 605M | No disponible | ar, en | Academica (other) | Morfologia arabe + logica |
| Qwen/Qwen3-0.6B (base) | 596M | No disponible | Multilingue | Apache 2.0 | Proposito general |
| Qwen2.5-0.5B | 494M | 32K (segun version) | Multilingue | Apache 2.0 | Proposito general |

La comparativa directa con otros modelos especializados en árabe clásico o lógica no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la expansión de vocabulario, el alineamiento DPO en lógica y la licencia restrictiva.

## Limitaciones y advertencias

- Techo de parámetros bajo: con ~0,6B no es adecuado para codebases multiarchivo ni para sustituir modelos de 70B+.
- Falacias circulares sutiles: el autor reconoce que tautologías muy sutiles pueden escapar a la detección.
- Sesgo de dominio: entrenado en lógica ghazaliana y lexicografía clásica; su comportamiento fuera de ese marco no está evaluado.
- Idiomas limitados a árabe e inglés; no se declara soporte de otras lenguas.
- Licencia no estándar (aynengine-uni-prishtina-academic): requiere revisión legal antes de cualquier uso comercial; no es Apache ni MIT.
- Benchmarks no verificados: los resultados de la model card provienen del autor y no hay evaluación independiente.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en razonamientos largos o contextos extensos.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones o documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enver/aynengine-qwen3-0.6b-mantiq
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio llama.cpp (conversion GGUF): https://github.com/ggerganov/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
