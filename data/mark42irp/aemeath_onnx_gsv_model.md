# Mark42IRP/Aemeath_onnx_GSV_model

## Resumen

Aemeath ONNX GPT-SoVITS Voice Pack es un paquete de inferencia de texto a voz (TTS) en formato ONNX, publicado por el usuario Mark42IRP, que implementa el pipeline completo de GPT-SoVITS para el personaje "Aemeath" (denominado internamente `aimisiV2`) destinado a una mascota de escritorio. No es un modelo de lenguaje generalista, sino un conjunto de pesos y recursos auxiliares (frontend G2P bilingüe chino-inglés, modelo acústico, encoder de hablante, CN-HuBERT y RoBERTa en chino) empaquetados para ejecución autónoma sin descargas adicionales.

El repositorio se distribuye en tres perfiles de precisión —Complete (FP32), Medium (FP16) y Saver (mixto QInt8/INT4/FP16)— con tamaños de entre 1,04 y 1,64 GiB comprimidos. La revisión 8 replica el orden completo del frontend chino de GPT-SoVITS: normalización de texto, conversión simplificado/tradicional, G2PW a nivel de frase, corrección por palabras, sandhi tonal, erhua y mapeo de fonemas. El modelo está orientado a la síntesis de voz con una voz concreta (clonación de voz zero-shot con audio de referencia), no a la generación de texto libre.

Su relevancia radica en que empaqueta todo el ecosistema de inferencia (incluidos modelos auxiliares que normalmente se descargan por separado) en un formato ONNX ejecutable en CPU por defecto, con soporte opcional de CUDA o DirectML, lo que facilita el despliegue en aplicaciones de escritorio. El repositorio, de 35,5 GB, no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS (TTS de dos etapas: modelo acústico/autorregresivo T2S + vocoder VITS; frontend G2P con G2PW, CN-HuBERT, speaker encoder y RoBERTa chino) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo TTS; la entrada es texto/fonemas con audio de referencia) |
| Tipos de cuantizacion | FP32 (Complete), FP16 (Medium), mixto QInt8/INT4/FP16 (Saver) |
| Idiomas soportados | zh, en |
| Licencia | other |
| Formato de pesos | ONNX (paquetes en archivos RAR con pesos externos y `manifest.json` por módulo) |

## Arquitectura y entrenamiento

El paquete sigue la arquitectura de GPT-SoVITS, un sistema de síntesis de voz few-shot que combina un modelo autorregresivo de texto/fonemas a tokens acústicos (T2S) con un vocoder VITS que convierte esos tokens en audio. El frontend lingüístico incluye G2PW (conversión grafema-fonema con desambiguación polifónica en chino), un encoder de hablante, CN-HuBERT como representación de contenido y un RoBERTa en chino para embeddings de texto. La revisión 8 reproduce el orden completo del frontend chino original de GPT-SoVITS: normalización, conversión simplificado/tradicional, G2PW a nivel de frase, corrección léxica, sandhi tonal, erhua y mapeo de fonemas.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documenta el origen de los pesos (si derivan de un checkpoint público de GPT-SoVITS ajustado sobre la voz del personaje). La innovación técnica destacable es de empaquetado y despliegue: los tres perfiles de precisión permiten ejecutar el pipeline en CPU con pesos externos y restauración a FP32 en tiempo de ejecución, y el paquete incluye todos los modelos auxiliares y las sumas SHA256 para verificación de integridad.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en chino e inglés, con una voz de personaje concreta.
- Clonación de voz few-shot mediante audio y texto de referencia incluidos en el paquete.
- Frontend G2P bilingüe completo: normalización de texto, conversión simplificado/tradicional, G2PW por frase, corrección de palabras, sandhi tonal, erhua y mapeo de fonemas.
- Inferencia en CPU por defecto, con soporte opcional de CUDA o DirectML si se instala el proveedor de ONNX Runtime correspondiente.
- Tres perfiles de precisión intercambiables (FP32, FP16, mixto QInt8/INT4/FP16) con el mismo contrato de petición.
- Verificación de integridad mediante `SHA256SUMS.txt` externo e interno.
- No dispone de tool calling, razonamiento multi-paso, visión, audio de entrada ni generación de texto libre: es exclusivamente un modelo TTS.

## Casos de uso

- Mascota de escritorio y asistentes de voz: el paquete está diseñado específicamente para el personaje `aimisiV2` del escritorio Aemeath, de modo que la aplicación puede sintetizar respuestas habladas con la voz del personaje sin descargar modelos auxiliares adicionales.
- Aplicaciones de escritorio con despliegue sin GPU: el perfil Saver (QInt8/INT4/FP16) y la ejecución en CPU por defecto permiten integrar TTS en equipos sin tarjeta gráfica dedicada, manteniendo un tamaño de paquete de 1,04 GiB comprimido.
- Sistemas de diálogo en chino con inglés intercalado: el frontend G2P bilingüe con G2PW, sandhi tonal y erhua cubre la síntesis de texto chino con préstamos o frases en inglés, un caso frecuente en asistentes para el mercado chino.
- Doblaje y locución de contenido para un personaje concreto: la clonación few-shot con audio de referencia permite generar locuciones con la timbre del personaje a partir de guiones de texto, sin reentrenar el modelo.
- Prototipado de videojuegos o experiencias interactivas: el contrato de petición estable entre revisiones y los tres perfiles de precisión facilitan cambiar entre máxima calidad (Complete) y máximo ahorro (Saver) según el presupuesto de recursos del cliente.
- Validación y auditoría de paquetes de voz: la inclusión de `manifest.json` con la precisión por módulo y de sumas SHA256 internas y externas permite verificar la integridad y reproducibilidad del paquete antes de activarlo en producción.
- Integración en pipelines de accesibilidad: generación de lectura en voz alta de texto en chino e inglés con una voz consistente, ejecutable localmente sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete está diseñado para ejecución en CPU por defecto; los perfiles comprimidos ocupan entre 1,04 y 1,64 GiB en disco y entre 1,20 y 1,94 GiB descomprimidos.
- GPU recomendadas: no se especifican modelos concretos. Se admite CUDA o DirectML si se instala el proveedor de ONNX Runtime correspondiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte de ONNX Runtime CUDA o DirectML, dado el tamaño reducido de los perfiles; no se publican requisitos mínimos concretos.
- Opciones de despliegue: ONNX Runtime (CPU por defecto; CUDA o DirectML opcionales). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo TTS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Aemeath ONNX GPT-SoVITS Voice Pack | TTS GPT-SoVITS, voz de personaje | zh, en | ONNX (paquetes RAR) | other | Tres perfiles de precisión; ejecución CPU por defecto; incluye modelos auxiliares |
| GPT-SoVITS (upstream) | TTS few-shot | zh, en, ja, ko, yue (según versión) | PyTorch | MIT (según repositorio upstream) | Proyecto base del que deriva este paquete; no verificado en la información disponible |
| Otros paquetes ONNX de GPT-SoVITS | TTS few-shot | variable | ONNX | variable | No se dispone de datos concretos de alternativas comparables en la información proporcionada |

No se dispone de datos de benchmarks ni de parámetros de modelos comparables en la información proporcionada, por lo que la comparativa se limita a características estructurales.

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos concretos; es imprescindible revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- El modelo está especializado en una única voz de personaje (`aimisiV2`); no es un TTS multihablante generalista salvo por la clonación few-shot con audio de referencia.
- Solo soporta chino e inglés; no hay soporte documentado de otros idiomas.
- No se documentan datos de entrenamiento, sesgos ni evaluación de calidad objetiva (MOS, WER), por lo que el rendimiento real no está verificado.
- El repositorio tiene 35,5 GB y distribuye los paquetes en archivos RAR; es necesario verificar las sumas SHA256 antes de extraer y activar.
- El perfil Saver es de precisión mixta (QInt8 en RoBERTa, INT4 en CN-HuBERT/T2S, FP16 en VITS/Speaker), no un cuantizado INT8 uniforme; puede haber degradación de calidad frente a Complete.
- La revisión 8 cambia el frontend chino respecto a revisiones anteriores; aunque el contrato de petición se mantiene, conviene validar la salida tras actualizar.
- No se registran descargas ni valoraciones, lo que impide inferir adopción o soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Mark42IRP/Aemeath_onnx_GSV_model
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
