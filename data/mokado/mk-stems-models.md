# Mokado/MK-Stems-models

## Resumen

MK-Stems-models es un repositorio de modelos ONNX en FP16 para separación de fuentes musicales (music source separation), publicado por Mokado (Mokado Audio) el 24 de diciembre de 2026. No contiene modelos entrenados por Mokado: es un paquete de 1,6 GB que redistribuye checkpoints abiertos de terceros convertidos a ONNX en media precisión, sin reentrenamiento, para ser consumidos por el plugin gratuito MK-Stems (VST3 para Windows).

El repositorio agrupa cinco modelos de separación de audio: Mel-Band RoFormer Vocals, BS-RoFormer Vocals ft1, Mel-Band RoFormer Dereverb, BS-RoFormer SW de 6 stems y DrumSep MDX23C de 6 stems (piezas de batería). Las arquitecturas subyacentes son BS-RoFormer y Mel-Band RoFormer (ByteDance, 2023) y MDX23C (TFC-TDF v3), con implementaciones derivadas de `lucidrains/BS-RoFormer`, `python-audio-separator` y `ZFTurbo/Music-Source-Separation-Training`.

Su relevancia es de infraestructura: proporciona a desarrolladores de audio y plugins DAW un formato ONNX FP16 portable y verificado por SHA-256, con código de conversión incluido, para ejecutar separación de stems en tiempo casi real sin depender de PyTorch en el entorno de despliegue. Los parámetros, el contexto y los datos de entrenamiento de cada checkpoint no están documentados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: BS-RoFormer y Mel-Band RoFormer (transformer con atención por bandas), MDX23C (TFC-TDF v3) |
| Parametros totales | no disponible (no se documentan por checkpoint) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelos de audio; ventana de segmentos no documentada) |
| Tipos de cuantizacion | FP16 unicamente (ONNX en media precisión) |
| Idiomas soportados | no disponible (dominio audio, no texto) |
| Licencia | Mixta: MIT (Mel-Band RoFormer Vocals, KimberleyJSN), GPL-3.0 (conversiones de anvuew), licencia no declarada (SW 6 stems y DrumSep MDX23C) |
| Formato de pesos | ONNX FP16 (acompañados de ficheros auxiliares `.*`; verificación por SHA-256) |

## Arquitectura y entrenamiento

Los modelos emplean dos familias de arquitectura. BS-RoFormer y Mel-Band RoFormer (Lu, Wang, Kong y Hung, ByteDance, 2023) son transformers con atención por bandas de frecuencia, que particionan el espectrograma para separar fuentes vocales e instrumentales con coste cuadrático reducido frente a la atención completa. MDX23C, en su variante TFC-TDF v3 (ZFTurbo), es una red convolucional/ temporal convolucional que opera sobre máscaras de espectrograma y se usa aquí para separar trastos de batería en seis stems.

Mokado no realiza entrenamiento ni ajuste fino: convierte los pesos originales a ONNX FP16 y publica el código de conversión en la carpeta `conversao/` (`exportar_modelos.py`, `roformer_onnx.py`, `kim_onnx.py`, `drumsep_onnx.py`, `mdx23c_tfc_tdf_v3.py` y `mokado_engine.py`, que carga los pesos originales con la arquitectura de `python-audio-separator`). No consta el número de tokens ni la composición de los datasets de entrenamiento originales, ni si se usaron técnicas de RLHF/DPO (no aplican a separación de audio).

## Capacidades

- Separación de fuente vocal (Mel-Band RoFormer Vocals, BS-RoFormer Vocals ft1) a partir de mezclas estéreo/mono.
- Dereverberación de pistas vocales (Mel-Band RoFormer Dereverb).
- Separación en 6 stems (BS-RoFormer SW 6 stems).
- Separación de piezas de batería en 6 stems (DrumSep MDX23C).
- Ejecución en formato ONNX FP16, apta para motores de inferencia no-PyTorch (ONNX Runtime) dentro de un plugin VST3 de Windows.
- Verificación de integridad de los ficheros por SHA-256 por parte del plugin.
- No dispone de tool calling, agentes, generación de texto, matemáticas ni capacidad multilingüe.
- No se documenta modo de razonamiento ni capacidades de visión o audio-entendimiento (solo audio-separación).

## Casos de uso

- Plugin DAW de separación de stems en tiempo casi real: MK-Stems descarga los ficheros ONNX y ejecuta la inferencia localmente en Windows, sin requerir PyTorch ni GPU dedicada; el modelo vocal Mel-Band RoFormer es el adecuado para extraer la voz principal.
- Karaokes y remixes: extracción de la pista vocal con BS-RoFormer Vocals ft1 para generar bases instrumentales o versiones remezcladas que respeten la licencia del modelo original.
- Limpieza de voz en producciones musicales: la variante Dereverb reduce la reverberación de tomas vocales antes de la mezcla, mejorando la inteligibilidad.
- Producción de 6 stems para mezcla y masterización: BS-RoFormer SW separa la mezcla en componentes (voz, batería, bajo, etc.) para remezclar en el DAW con control por pista.
- Análisis de la batería: DrumSep MDX23C descompone el kit en piezas (bombo, caja, hi-hat, toms, crash/ride), útil para transcripción percusiva, sustitución de muestras o cuantización.
- Pipelines de machine learning en servidores ligeros: al ser ONNX FP16, los modelos se integran en servicios de procesamiento de audio (ONNX Runtime) con requisitos de memoria reducidos frente a los checkpoints FP32 originales.
- Investigación y reproducción: el código de conversión (`conversao/`) permite replicar la conversión y auditar la fidelidad frente a los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible por checkpoint. El tamaño del repositorio (1,6 GB en total para cinco modelos ONNX FP16) sugiere del orden de varios centenares de MB por modelo en memoria de trabajo, pero no hay cifras oficiales.
- GPU recomendadas: no disponible. Al ser inferencia ONNX, se puede ejecutar en CPU y en GPU con ONNX Runtime (DirectML/CUDA), pero el autor no publica recomendaciones.
- Uso en GPU de consumo: plausible para Raspberry Pi/PC con CPU y para GPUs de consumo (RTX 3060/4060 o superiores), sin datos verificados de latencia.
- Opciones de despliegue: ONNX Runtime (principal), integrado en el plugin VST3 MK-Stems para Windows; también utilizable desde Python con `onnxruntime` en Linux/macOS. No es compatible con vLLM, llama.cpp, Ollama ni TGI (no son modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | MK-Stems-models | Demucs v4 (htdemucs) | BS-RoFormer (original, KimberleyJSN) |
|---|---|---|---|
| Tipo | Paquete ONNX FP16 de 5 modelos | Modelo de separación (PyTorch) | Checkpoint vocal en PyTorch/SAFETENSORS |
| Arquitectura | BS-RoFormer, Mel-Band RoFormer, MDX23C | Híbrido híbrido transformer/conv | BS-RoFormer |
| Formato | ONNX FP16 | PyTorch | PyTorch |
| Licencia | Mixta (MIT, GPL-3.0, no declarada) | MIT | MIT/según repo |
| Uso comercial | Condicionado (GPL-3.0 obliga a liberar derivados; dos modelos sin licencia) | MIT, sin restricción | Según repo original |
| Disponibilidad | Repo Hugging Face, 0 descargas | Repo Meta, ampliamente usado | Repos Hugging Face |

No hay datos de benchmarks en el repositorio, por lo que no es posible comparar calidad SDR/SIR frente a Demucs o a los checkpoints originales.

## Limitaciones y advertencias

- Licencias mixtas: las dos conversiones de anvuew (BS-RoFormer Vocals ft1 y Mel-Band RoFormer Dereverb) son obras derivadas bajo GPL-3.0, lo que obliga a liberar el código derivado si se redistribuye.
- BS-RoFormer SW 6 stems y DrumSep MDX23C no tienen licencia declarada y su origen no se ha podido confirmar; uso comercial arriesgado hasta aclaración con los autores.
- No consta autorización explícita de los autores originales para la redistribución en este repositorio; Mokado indica que abrirán discusión a solicitud de los autores.
- Al ser modelos de audio, no ofrecen capacidades de texto, código, visión ni razonamiento; no deben usarse fuera de su dominio.
- No se documentan sesgos, idiomas ni límites de contexto; el riesgo de artefactos (bleeding entre stems, voces fantasma) es propio de estos modelos y no está cuantificado aquí.
- Al no haber benchmarks ni parámetros documentados, no es posible garantizar calidad objetiva frente a los checkpoints originales en FP32.
- Windows es la plataforma del plugin; en otros sistemas se requiere integrar manualmente ONNX Runtime.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mokado/MK-Stems-models
- Licencias y créditos: https://huggingface.co/Mokado/MK-Stems-models/blob/main/CREDITOS_E_LICENCAS.txt
- Mel-Band RoFormer (KimberleyJSN, MIT): https://huggingface.co/KimberleyJSN/melbandroformer
- BS-RoFormer (anvuew, GPL-3.0): https://huggingface.co/anvuew/BS-RoFormer
- Dereverb Mel-Band RoFormer (anvuew, GPL-3.0): https://huggingface.co/anvuew/dereverb_mel_band_roformer
- Espejo BS-RoFormer SW 6 stems: https://huggingface.co/koidn/BS-RoFormer-SW-6stem
- Espejo audio-separator-models (DrumSep MDX23C): https://huggingface.co/Eddycrack864/audio-separator-models
- Implementación de referencia BS-RoFormer: https://github.com/lucidrains/BS-RoFormer
- Implementación python-audio-separator: https://github.com/karaokenerds/python-audio-separator
- Código MDX23C: https://github.com/ZFTurbo/Music-Source-Separation-Training
