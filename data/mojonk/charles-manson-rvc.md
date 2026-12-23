# mojonk/charles-manson-rvc

## Resumen

`mojonk/charles-manson-rvc` es un repositorio de modelos de conversión de voz (voice conversion) basados en RVC v2 (Retrieval-based Voice Conversion, versión 2) a 40 kHz, entrenados para replicar la voz de Charles Manson. El autor, mojonk, publica dos variantes empaquetadas en archivos ZIP: una híbrida (canto y habla) y otra orientada exclusivamente al habla. Cada paquete contiene el checkpoint del modelo (`.pth`) y su índice de características (`.index`), necesarios para el pipeline de inferencia de RVC.

El modelo no es un modelo de lenguaje ni un sistema de generación de voz desde texto: es un conversor de voz que transforma una grabación de entrada (cantada o hablada) en la voz objetivo, manteniendo el contenido prosódico y fonético de la fuente. Se entrenó en una instancia alquilada de RunPod con una RTX 4090 en diciembre de 2026, durante 160 épocas, sobre datasets de 28,2 y 24,1 minutos respectivamente.

Su relevancia es acotada: se trata de un artefacto de uso experimental o de aficionado, sin benchmarks publicados, sin pipeline declarado en Hugging Face y con una licencia genérica "other" que no especifica términos. El tamaño del repositorio es de 0,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RVC v2 (Retrieval-based Voice Conversion), 40 kHz |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de conversión de voz) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (términos no especificados) |
| Formato de pesos | `.pth` (checkpoint) + `.index` (índice de características), empaquetados en ZIP |

## Arquitectura y entrenamiento

RVC v2 es una arquitectura de conversión de voz basada en redes neuronales que combina un extractor de características (en este caso, seguimiento de tono RMVPE) con un generador y un índice de recuperación de características para preservar el timbre objetivo. El modelo opera a 40 kHz, lo que permite reconstruir contenido de alta frecuencia en la voz convertida.

El entrenamiento se realizó durante 160 épocas en una RTX 4090 alquilada en RunPod (diciembre de 2026). El modelo híbrido se entrenó con 564 segmentos (28,2 minutos) compuestos al 50 % por voces aisladas de *LIE* en FLAC sin pérdida y al 50 % por *Manson Speaks*. El modelo de habla se entrenó con 465 segmentos (24,1 minutos) de *Manson Speaks*, filtrados con ECAPA. Todos los stems de entrenamiento se limpiaron con separación vocal BS-RoFormer, Mel-Band RoFormer Karaoke (para eliminar coros) y Mel-Band RoFormer dereverb. No se documenta el uso de RLHF, DPO ni técnicas de alineación.

## Capacidades

- Conversión de voz de canto a la voz objetivo (variante híbrida).
- Conversión de voz hablada a la voz objetivo (ambas variantes; la de habla está especializada).
- Conversión orientada a rap y TTS (variante de habla).
- Seguimiento de tono mediante RMVPE.
- Control de inferencia mediante parámetros de pitch, index rate (0,75–0,85 recomendado) y protect (0,33 recomendado).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües declaradas.
- No es un modelo de generación de texto ni de visión.

## Casos de uso

- **Doblaje y recreación de voz para proyectos creativos**: el modelo convierte una locución grabada en la voz objetivo, útil en cortometrajes, podcast de ficción o proyectos de audio experimental donde se necesite una voz concreta.
- **Conversión de canto en producción musical amateur**: la variante híbrida permite transformar pistas vocales cantadas manteniendo la melodía y el tono originales, con un index rate de 0,75–0,85 para equilibrar fidelidad y estabilidad.
- **Generación de voz para TTS**: la variante de habla puede alimentarse con la salida de un sistema TTS para obtener una voz sintética con el timbre objetivo, encadenando TTS + RVC.
- **Prototipado de pipelines de voice conversion**: sirve como caso de prueba para desarrolladores que quieran evaluar RVC v2 a 40 kHz con RMVPE y ajustar parámetros de inferencia.
- **Investigación sobre separación vocal y limpieza de datasets**: el repositorio documenta el uso de BS-RoFormer, Mel-Band RoFormer Karaoke y dereverb, lo que lo convierte en referencia práctica para preparar datasets de voz.
- **Experimentos de clonación de voz con fines educativos**: útil para estudiar cómo se comporta RVC v2 con datasets pequeños (24–28 minutos) y qué limitaciones aparecen en la generalización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; RVC v2 a 40 kHz suele ejecutarse en GPU de consumo, pero no se especifica un mínimo.
- GPU recomendadas: el entrenamiento se realizó en una RTX 4090; no se documentan requisitos de inferencia.
- Compatibilidad con GPU de consumo: previsiblemente sí (el entrenamiento se hizo en una RTX 4090), pero no está confirmado en la model card.
- Opciones de despliegue: no se documentan; RVC se ejecuta habitualmente con el repositorio RVC-Project o interfaces como Applio, pero no aparecen en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| mojonk/charles-manson-rvc | RVC v2, conversión de voz | 40 kHz | other (no especificada) | Hugging Face, 0 descargas |
| RVC v2 base (RVC-Project) | RVC, conversión de voz | 32–48 kHz según configuración | MIT (según el proyecto original) | Repositorio público |
| Applio | Framework de conversión de voz | variable | MIT (según el proyecto) | GitHub |
| Seed-VC | Conversión de voz zero-shot | variable | no disponible | Repositorio público |

La comparación se limita a la categoría funcional (conversión de voz); no hay datos de rendimiento comparativo en la información disponible.

## Limitaciones y advertencias

- **Riesgo de uso indebido**: el modelo replica la voz de una persona real fallecida (Charles Manson), lo que plantea problemas éticos y legales graves en materia de derechos de imagen, voz y difusión de contenido sensible.
- **Licencia ambigua**: la licencia "other" no especifica términos de uso comercial, atribución ni restricciones; no se puede asumir uso comercial permitido.
- **Sin benchmarks**: no hay métricas objetivas de calidad, similitud de voz ni inteligibilidad.
- **Dataset pequeño**: 24–28 minutos de audio pueden provocar sobreajuste y artefactos en entradas fuera de dominio.
- **Sin pipeline declarado**: la model card no indica el pipeline de Hugging Face, lo que complica la integración automática.
- **Sin soporte multilingüe declarado**: no se especifican idiomas; el comportamiento en idiomas distintos del inglés no está documentado.
- **Dependencia de parámetros manuales**: la calidad depende de ajustar pitch, index rate y protect, sin valores por defecto garantizados.
- **Riesgo de alucinación en el sentido de artefactos de audio**: la conversión puede introducir ruido, inestabilidad tonal o pérdida de inteligibilidad en segmentos difíciles.

## Enlaces

- Hugging Face: https://huggingface.co/mojonk/charles-manson-rvc
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
