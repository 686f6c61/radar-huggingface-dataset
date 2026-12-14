# codebucketsolutions/snac-24khz-onnx

## Resumen

SNAC 24 kHz decoder (ONNX) es la exportación a formato ONNX del decodificador del códec neuronal SNAC de 24 kHz, desarrollado originalmente por Hubert Siuzdak y Descript. El modelo convierte códigos discretos de audio (generados por modelos de texto-a-voz tipo Orpheus, como Orpheus, Veena, Svara o snorTTS) en señal de audio a 24 kHz, sin necesidad de depender de PyTorch en tiempo de inferencia.

Se distribuye en dos precisiones (fp32 de 52,6 MB y fp16 de 26,4 MB) bajo licencia MIT, con un tamaño de repositorio de 0,1 GB. Su relevancia radica en que permite integrar la decodificación de audio en servidores de voz ligeros y sin framework de deep learning pesado, lo que simplifica el despliegue en producción de pipelines TTS.

La información disponible corresponde exclusivamente a la model card del repositorio; no se han publicado datos de arquitectura interna, entrenamiento ni benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de códec neuronal SNAC (exportado a ONNX); arquitectura interna no disponible |
| Parametros totales | No disponible (tamaño de fichero: 52,6 MB en fp32, 26,4 MB en fp16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y fp16; int8 no soportada (falla con ruido audible) |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`snac_24khz_decoder.onnx`, `snac_24khz_decoder_fp16.onnx`) |

## Arquitectura y entrenamiento

El modelo es un decodificador de códec neuronal SNAC de 24 kHz exportado a ONNX mediante el script `tools/export_snac_onnx.py` del servidor de voz bolo. La arquitectura interna del decodificador no se detalla en la información disponible; se sabe que recibe tres entradas de códigos discretos con jerarquía temporal (`codes_0` de forma `[B, T]`, `codes_1` de forma `[B, 2T]` y `codes_2` de forma `[B, 4T]`, todas int64 en el rango 0..4095) y produce una salida de audio `[B, 1, 2048·T]` en float32 a 24 kHz.

Los bloques de ruido del decodificador se mantienen (aleatorios, igual que en PyTorch). La exportación se verificó contra SNAC en PyTorch con el término de ruido desactivado en ambos lados, según el fichero `snac_onnx.json`. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste (RLHF, DPO) en la información proporcionada.

## Capacidades

- Decodificación de códigos discretos de audio a señal PCM de 24 kHz.
- Compatible con códigos generados por modelos TTS tipo Orpheus (Orpheus, Veena, Svara, snorTTS).
- Inferencia sin PyTorch (torch-free) mediante runtime ONNX.
- Dos precisiones disponibles: fp32 y fp16.
- Entrada jerárquica multi-escala (T, 2T y 4T) con vocabulario de 4096 códigos por nivel.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; es exclusivamente un decodificador de audio.
- Soporte multilingüe no disponible (no procesa texto).

## Casos de uso

- Servidores TTS ligeros: integrar la decodificación de audio en un servidor de voz (como el servidor bolo mencionado en la model card) sin arrastrar PyTorch, reduciendo el tamaño de la imagen de despliegue y las dependencias.
- Pipelines de texto-a-voz con Orpheus: decodificar los códigos producidos por modelos Orpheus, Veena, Svara o snorTTS para obtener audio reproducible a 24 kHz.
- Despliegue en entornos con restricciones de memoria: la variante fp16 (26,4 MB) permite ejecutar la decodificación en dispositivos con poca VRAM o incluso en CPU con runtime ONNX.
- Servicios de voz en tiempo real: al ser un decodificador compacto y sin framework pesado, es adecuado para servicios de baja latencia que convierten códigos en audio bajo demanda.
- Integración en aplicaciones de accesibilidad: generar voz sintética a partir de códigos precalculados en aplicaciones de lectura de texto en dispositivos con recursos limitados.
- Prototipado e investigación en códecs neuronales: usar la exportación ONNX para comparar la salida del decodificador con la implementación de PyTorch (con el término de ruido desactivado) y validar pipelines de audio.
- Empaquetado multiplataforma: al ser ONNX, puede ejecutarse con runtimes compatibles (ONNX Runtime) en Windows, Linux, macOS y navegador, facilitando la portabilidad de la decodificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación mencionada es la comprobación de la salida frente a SNAC en PyTorch con el término de ruido desactivado en ambos lados (fichero `snac_onnx.json`), sin métricas numéricas publicadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de los ficheros (52,6 MB en fp32, 26,4 MB en fp16) sugiere un consumo de memoria muy reducido, apto para GPU de gama baja y CPU.
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) debería ser suficiente, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer actual e incluso en CPU, dado el tamaño del fichero; no hay confirmación oficial en la información disponible.
- Opciones de despliegue: ONNX Runtime (la librería declarada es `onnx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un decodificador de audio de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| codebucketsolutions/snac-24khz-onnx | Decodificador de códec neuronal (ONNX) | 52,6 MB (fp32) / 26,4 MB (fp16) | No disponible | MIT | ONNX |
| hubertsiuzdak/snac_24khz | Códec neuronal SNAC original | No disponible | No disponible | MIT | PyTorch (según model card base) |
| Alternativas ONNX de códecs de audio | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base original (SNAC 24 kHz de Hubert Siuzdak, MIT) y a esta exportación ONNX; no se dispone de información sobre otros decodificadores ONNX comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización int8 de este decodificador falla con ruido audible; solo deben usarse fp32 o fp16.
- Los bloques de ruido del decodificador son aleatorios (igual que en PyTorch), por lo que la salida no es determinista bit a bit.
- La validación frente a PyTorch se realizó con el término de ruido desactivado en ambos lados; no hay garantía de equivalencia exacta con el ruido activo.
- Es exclusivamente un decodificador: no genera texto, no razona, no soporta tool calling ni agentes.
- No se dispone de información sobre sesgos, alucinaciones o limitaciones de idioma (no aplica al ser un modelo de audio).
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright original (Descript 2023, Hubert Siuzdak 2024).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/codebucketsolutions/snac-24khz-onnx
- Modelo base SNAC 24 kHz: https://huggingface.co/hubertsiuzdak/snac_24khz
- Repositorio SNAC (referencia de la model card): no disponible como enlace explícito en la información proporcionada
- Script de exportación `tools/export_snac_onnx.py`: no disponible como enlace explícito en la información proporcionada
- Fichero de verificación `snac_onnx.json`: no disponible como enlace explícito en la información proporcionada
