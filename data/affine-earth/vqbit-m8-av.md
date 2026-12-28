# Affine-Earth/vqbit-m8-av

## Resumen
`vqbit-m8-av` es un modelo multimodal de la organización Affine-Earth, publicado en Hugging Face con pipeline `image-text-to-text`. El autor lo presenta como parte de un estudio de "zero-float benchmarks" (wave-af-genesis1-study101-asc10) ejecutado sobre una malla de 11 celdas AArch64, con 84 herramientas MCP activas y con el sello `amb128:7dc108b7ec07bba7887b9a9963b952bc`.

La model card no documenta arquitectura, número de parámetros, ventana de contexto ni datos de entrenamiento: solo incluye una tabla de resultados de evaluación y metadatos de sincronización. Es relevante ahora por su peculiaridad metodológica (verificación automatizada con SHA-256 y manifiesto sellado), no por unas prestaciones de modelo convencionales que no se han especificado.

Idioma declarado: inglés. Licencia: "other", sin términos detallados en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | `other` (sin terminos detallados) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura del modelo ni el corpus de entrenamiento, el número de tokens ni si hubo RLHF o DPO. Los tags de la model card (`zero-float`, `vqbit`, `asc-1.0`, `study-101`) apuntan a un proyecto de benchmarks y no a detalles de la red neuronal.

Lo único verificable son credenciales de sincronización y evaluación: el modelo se sincroniza desde `Affine-Earth/Affine.Earth-Benchmarks` con el sello de manifiesto `amb128:7dc108b7ec07bba7887b9a9963b952bc`, hash SHA-256 del ComputeNode `631bc3497f3ee07150b84c0f01d790e2e3775331e38e972ea164cb45ceeb34ff`, hash del Wasm Calculator `ca810c32314bab96ab3e1567a95740bfb04d071809a1fdf22c24b886e9e8e472`, certificado el 2026-12-21T21:19:27Z y condiciones `FLOAT_OPCODES == 0` y `wrong_rows == 0`. La malla se describe como 11 celdas AArch64 bare-metal en `hel1`/`nbg1` con 84 herramientas MCP ("cobot").

## Capacidades
- Pipeline declarado: `image-text-to-text` (entrada de imagen y texto con salida de texto).
- Evaluaciones que el autor reporta como superadas: razonamiento científico (GPQA-Diamond, SciBench), código (BigCodeBench-Hard), llamada a funciones/tools (BFCL-V4), medicina (MedQA-USMLE), biofísica (Study-101-Biophysics-Z4) y robótica (ASC-1.0-Shield8-Robotics).
- Soporte de tool calling: se infiere de BFCL-V4 (99,25% closed), pero no se documenta el protocolo ni el esquema de llamadas.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo thinking, audio, vídeo, decodificación especulativa): no disponibles.

## Casos de uso
- Validación de modelos de razonamiento científico: usar `vqbit-m8-av` como referencia en pipelines de evaluación con GPQA-Diamond y SciBench, dado el 100% y 93,06% reportados respectivamente.
- Generación y revisión de código de dificultad alta: adecuado para tareas tipo BigCodeBench-Hard (100% closed), aunque no hay datos de latencia ni de coste por token.
- Agentes con tool calling: sus resultados en BFCL-V4 (3449/3475, 99,25%) lo hacen candidato para orquestación con herramientas MCP en entornos de investigación.
- Robótica normativa: el 24/24 en ASC-1.0-Shield8-Robotics permite usarlo como comprobador de puertas normativas en simulaciones con interlock de 34 "flicks".
- Análisis de imagen con texto complementario: por su pipeline `image-text-to-text`, útil en tareas de descripción o clasificación multimodal, aunque sin benchmarks propios de visión.
- Biofísica computacional: escenario experimental de cálculo con rotores de Cayley (Study-101-Biophysics-Z4, 24/24) en entornos de verificación matemática exacta.

## Benchmarks y rendimiento

| Suite | Closed / Total | Exact Pass % | Wrong |
|---|---|---|---|
| GPQA-Diamond | 198/198 | 100,00% | 0 |
| BigCodeBench-Hard | 148/148 | 100,00% | 0 |
| BFCL-V4 | 3449/3475 | 99,25% | 0 |
| SciBench | 644/692 | 93,06% | 0 |
| MedQA-USMLE | 767/1273 | 60,25% | 0 |
| Study-101-Biophysics-Z4 | 24/24 | 100,00% | 0 |
| ASC-1.0-Shield8-Robotics | 24/24 | 100,00% | 0 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible (no se dan parámetros ni cuantizaciones).
- GPU recomendadas: no disponibles; el autor menciona "cattle cells" AArch64 bare-metal en `hel1`/`nbg1`, sin especificar aceleradores.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no disponibles; se mencionan herramientas MCP y un "Wasm Calculator" propio, sin referencias a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible: la información no identifica modelos comparables ni cifras de terceros para establecer una tabla.

## Limitaciones y advertencias
- La model card no documenta arquitectura, tamaño, contexto ni datos de entrenamiento; es insuficiente para uso en producción sin verificación.
- Los resultados de benchmarks son declarados por el autor, sin reproducción independiente ni baseline comparado.
- Riesgo de alucinación: no evaluado; no hay datos de calibración ni de tasas de error en tareas abiertas.
- Sesgos conocidos: no disponibles; idioma restringido a inglés.
- Licencia `other` sin texto publicado: posibles restricciones de uso comercial indeterminadas.
- Pipeline `image-text-to-text` sin métricas específicas de visión; la información disponible no cubre capacidades de imagen más allá de la etiqueta.
- Los identificadores de benchmarks (Study-101, ASC-1.0) y la terminología (`zero-float`, `vqbit`, `amb128`) no remiten a estándares de evaluación reconocidos en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Affine-Earth/vqbit-m8-av
- Repositorio de benchmarks citado: `Affine-Earth/Affine.Earth-Benchmarks` (sin URL directa en la información disponible)
- Paper, blog, demo o código adicionales: no disponibles.
