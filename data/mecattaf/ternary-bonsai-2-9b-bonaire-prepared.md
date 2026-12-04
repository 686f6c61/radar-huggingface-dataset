# mecattaf/Ternary-Bonsai-2-9B-Bonaire-Prepared

## Resumen

Ternary Bonsai 2 9B Bonaire Prepared es un artefacto de investigación publicado por el usuario mecattaf que preserva, en un formato reversible denominado `BONAIRE-PREPARED-WEIGHTS-1`, los pesos completos del modelo Ternary Bonsai 2 9B de Prism ML, originalmente distribuido en GGUF con cuantización ternaria. No se trata de un modelo nuevo ni de un reentrenamiento: es una preparación offline de los pesos publicados, pensada para su eventual despliegue sobre la GPU Liverpool de la PlayStation 4 original (2013) y el toolchain gfx704 de la arquitectura Bonaire de AMD.

El repositorio contiene dos variantes derivadas de los ficheros GGUF originales, `Ternary-Bonsai-2-9B-PTQ1_0.gguf` (1.997.486.976 bytes) y `Ternary-Bonsai-2-9B-PQ2_0.gguf` (2.416.851.840 bytes), con verificación de reconstrucción byte a byte del GGUF completo: cada tensor, metadatos, cabecera, huecos de alineación y byte final. La preparación no modifica valores de tensor, bits de escala ni codecs; únicamente reorganiza el almacenamiento en un contenedor indexado.

Es relevante ahora por su carácter experimental: explora la viabilidad de ejecutar modelos de lenguaje cuantizados de forma agresiva (ternaria) en hardware de consumo no convencional, concretamente una consola de 2013. El autor declara explícitamente `inference_supported: false` y `console_qualified: false`, por lo que se trata de material de investigación, no de un modelo listo para producción ni para inferencia directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Ternary Bonsai 2 9B; arquitectura transformer no confirmada en la informacion) |
| Parametros totales | 9B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se menciona un "16K validation floor" en el runtime, no confirmado como contexto del modelo) |
| Tipos de cuantizacion | Ternaria: PTQ1_0 y PQ2_0 (codecs del GGUF original) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); herramientas de ingenieria GPL-3.0 |
| Formato de pesos | `BONAIRE-PREPARED-WEIGHTS-1` (weights.bin + weights.index.json `BNR-WEIGHT-IDX-1` + source.header.bin + source.padding.bin); origen GGUF |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Ternary Bonsai 2 9B (número de capas, atención, dimensiones ocultas ni composición del dataset de entrenamiento). Lo que sí se detalla es el proceso de preparación: los pesos publicados en GGUF se descomponen en cuatro payloads (`weights.bin`, `weights.index.json`, `source.header.bin` y `source.padding.bin`) que, junto con `manifest.json`, permiten reconstruir exactamente el fichero original. Las matrices PTQ1_0 pueden usar un layout de preparación de 64 filas verificado; Maple TQ1_0 tiene su propio codec e interleave; el resto de codecs conservan los bloques fuente exactos.

No hubo entrenamiento ni recuantización: la preparación es una transformación de contenedor reversible. El autor conserva los bits de escala, los valores de tensor y los codecs publicados, y registra en `verification.json` el resultado real de reconstrucción y los hashes de las herramientas. El índice offline `BNR-WEIGHT-IDX-1` no sustituye al índice ejecutable `BNR-MODEL-IDX-1`, y los bytes de tokenizer retenidos no constituyen una implementación de tokenizer.

## Capacidades

- Preservación íntegra de los pesos del modelo Ternary Bonsai 2 9B en dos variantes ternarias (PTQ1_0 y PQ2_0).
- Reconstrucción byte a byte del GGUF original, incluyendo metadatos, cabecera, alineación y byte final.
- Verificación criptográfica mediante `checksums.json`, `manifest.json` y `publication-files.json`.
- Retención de los bytes del tokenizer original (sin implementación funcional).
- Integración prevista con el motor Bonaire (repositorio `mecattaf/bonaire-engine`) mediante `engine-source.json`.
- No soporta inferencia directa: `inference_supported: false`.
- No está cualificado para consola: `console_qualified: false`.
- No incluye grafo ejecutable completo, integración de tokenizer ni chat-template.

## Casos de uso

- Investigación sobre cuantización ternaria: permite a investigadores analizar los pesos ternarios originales de un modelo de 9B sin depender del GGUF, verificando la fidelidad de la reconstrucción frente al fichero fuente.
- Auditoría de procedencia de pesos: los hashes SHA256 y los ficheros de verificación permiten comprobar que un checkpoint publicado no ha sido alterado, útil en flujos de compliance y reproducibilidad.
- Desarrollo de motores de inferencia para hardware legacy: sirve como material de partida para implementar un grafo ejecutable sobre la GPU Liverpool de PS4 y el toolchain gfx704.
- Experimentación con formatos de contenedor reversibles: el esquema `BONAIRE-PREPARED-WEIGHTS-1` puede estudiarse como diseño de empaquetado indexado para pesos cuantizados.
- Docencia y divulgación: ilustra el proceso completo de preservación de un checkpoint, desde el GGUF original hasta la verificación byte a byte, con artefactos reproducibles.
- Base para pipelines de cualificación por consola: el autor indica que aún se requieren pruebas numéricas end-to-end y cualificación por consola, por lo que este repositorio alimenta ese trabajo futuro.
- Comparación de codecs ternarios: al conservar PTQ1_0 y PQ2_0 por separado, permite estudiar diferencias de tamaño (1,99 GB frente a 2,42 GB) y de layout entre ambos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que no existe ninguna afirmación de throughput, comportamiento térmico, ajuste de memoria ni ejecución en consola original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica estimaciones; además, la inferencia no está soportada por este repositorio.
- GPU objetivo declarada: GPU Liverpool de la PlayStation 4 original (2013), arquitectura Bonaire, toolchain gfx704.
- GPU recomendadas para uso convencional: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el foco es hardware de consola.
- Opciones de despliegue: motor Bonaire (`mecattaf/bonaire-engine`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no realiza ninguna afirmación al respecto.
- Restricciones del runtime: se menciona un "16K validation floor", KV en FP16 y estado recurrente en FP32, sujeto a las puertas de refrigeración, memoria y recuperación de cada unidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Ternary Bonsai 2 9B Bonaire Prepared (este) | 9B | no disponible | Ternaria (PTQ1_0, PQ2_0) | Apache-2.0 | Artefacto de preparacion, sin inferencia |
| prism-ml/Ternary-Bonsai-2-9B-gguf | 9B | no disponible | Ternaria (GGUF) | Apache-2.0 | Modelo base publicado |
| Garlic Qwen3.5 Q3/Q4 (mencionado) | no disponible | no disponible | Q3/Q4 | no disponible | Modelo distinto, no equivalente |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y estado de disponibilidad.

## Limitaciones y advertencias

- No soporta inferencia: `inference_supported: false`; no incluye comando listo para ejecutar en PS4.
- No está cualificado para consola: `console_qualified: false`; faltan grafo ejecutable, tokenizer, chat-template, comprobaciones numéricas end-to-end y cualificación por consola.
- No es un modelo nuevo ni un fine-tuning: es una preparación de contenedor; no debe citarse como checkpoint alternativo.
- No es el modelo Qwen3.5 Q3/Q4 de Garlic; la preservación del codec no implica que compartan grafo ejecutable.
- Los bytes de tokenizer retenidos no constituyen una implementación funcional de tokenizer.
- El índice offline `BNR-WEIGHT-IDX-1` no sustituye al índice ejecutable `BNR-MODEL-IDX-1`.
- Sin datos publicados de sesgos, alucinación, rendimiento multilingüe ni comportamiento en producción.
- Licencia Apache-2.0 para los pesos, pero las herramientas de ingeniería son GPL-3.0 y se referencian por separado; no se relicencian por esta model card.
- Riesgo de alucinación y sesgos: no evaluables sin inferencia funcional.
- Uso comercial: permitido por Apache-2.0 en los pesos, pero el artefacto no es desplegable tal cual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mecattaf/Ternary-Bonsai-2-9B-Bonaire-Prepared
- Modelo base en Hugging Face: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/tree/82265ccc78ddaac4700286a35e9badcc32376dd9
- Motor Bonaire (repositorio de ingeniería): https://github.com/mecattaf/bonaire-engine
