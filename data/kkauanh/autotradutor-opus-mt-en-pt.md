# Kkauanh/autotradutor-opus-mt-en-pt

## Resumen

AutoTradutor opus-mt-en-pt es una conversión a ONNX con cuantización dinámica int8 del modelo de traducción automática Helsinki-NLP/opus-mt-tc-big-en-pt, desarrollado originalmente por el grupo OPUS-MT de la Universidad de Helsinki (Jörg Tiedemann y equipo) y empaquetado por el usuario Kkauanh para su uso en un mod de Minecraft que traduce inglés a portugués de Brasil de forma offline.

El modelo original es un transformer encoder-decoder de arquitectura Marian, entrenado para traducción en la dirección inglés a portugués dentro de la familia tc-big de OPUS-MT. La versión publicada aquí separa el modelo en dos grafos ONNX (encoder y decoder sin caché) junto con el tokenizador SentencePiece, y reduce el peso de los pesos mediante cuantización dinámica a int8 con onnxruntime.

Su relevancia práctica es acotada: no es un modelo nuevo ni un fine-tuning, sino una redistribución optimizada para inferencia local en entornos con recursos limitados (por ejemplo, un mod de juego que necesita traducciones sin conexión). El repositorio ocupa 1,7 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantizacion dinamica con onnxruntime) |
| Idiomas soportados | ingles (en) y portugues (pt) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx) y tokenizer.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es Marian, un transformer encoder-decoder estándar para traducción automática neuronal. El modelo base, Helsinki-NLP/opus-mt-tc-big-en-pt, pertenece a la serie tc-big de OPUS-MT, entrenada sobre corpus paralelos del proyecto OPUS. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La innovación técnica de esta publicación concreta no está en el entrenamiento, sino en el empaquetado para inferencia: el encoder recibe input_ids y attention_mask y devuelve los estados ocultos; el decoder funciona sin caché (recibe decoder_input_ids, encoder_hidden_states y encoder_attention_mask y devuelve log-probabilidades del siguiente token). Los pesos se cuantizaron a int8 mediante quantize_dynamic de onnxruntime para reducir el tamaño y facilitar la ejecución offline en el mod AutoTradutor de Minecraft.

## Capacidades

- Traducción automática de inglés a portugués (orientada al portugués de Brasil según la model card).
- Ejecución offline mediante ONNX Runtime, sin dependencia de servicios en la nube.
- Tokenización con SentencePiece incluida en tokenizer.json.
- Inferencia en dos pasos separados (encoder y decoder sin caché), lo que simplifica la integración en aplicaciones ligeras.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Soporte multilingüe limitado exclusivamente al par en-pt.

## Casos de uso

- Traducción offline dentro de mods de Minecraft: el modelo se invoca desde el mod AutoTradutor para traducir textos del juego (diálogos, nombres de objetos, mensajes) de inglés a portugués sin conexión a internet, aprovechando el formato ONNX y la cuantización int8 para reducir el consumo de recursos.
- Localización de mods y contenido de juegos: permite traducir cadenas de texto de forma masiva y local antes de empaquetarlas, sin depender de APIs externas.
- Traducción de documentación técnica breve: para textos en inglés de longitud moderada, el modelo ofrece una alternativa ligera ejecutable en CPU.
- Herramientas de escritorio sin conexión: aplicaciones que necesiten traducción en-pt en entornos aislados (por ejemplo, equipos sin acceso a red) pueden integrar los grafos ONNX con onnxruntime.
- Prototipado de pipelines de traducción: sirve como componente base para experimentar con cuantización, latencia y despliegue en entornos embebidos.
- Procesamiento por lotes de textos cortos: la ausencia de caché en el decoder simplifica el batching, adecuado para traducir listas de cadenas de forma secuencial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,7 GB y los pesos están cuantizados a int8, por lo que la huella en memoria es inferior a la del modelo base en fp32.
- GPU recomendadas: no se especifican; al ser un modelo Marian de tamaño moderado y cuantizado, es viable en GPU consumer y en CPU.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con varios GB de VRAM, aunque no se aportan cifras concretas.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kkauanh/autotradutor-opus-mt-en-pt | no disponible | no disponible | en, pt | CC-BY-4.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-tc-big-en-pt | no disponible | no disponible | en, pt | CC-BY-4.0 | safetensors/PyTorch |
| Otros modelos OPUS-MT en-pt | no disponible | no disponible | en, pt | variable | PyTorch/ONNX |

La diferencia principal frente al modelo base es el formato (ONNX int8 frente a pesos originales) y el objetivo de despliegue offline; no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El decoder no usa caché, lo que puede aumentar el coste computacional en secuencias largas.
- El modelo está orientado a un caso de uso muy concreto (traducción en-pt para un mod de Minecraft) y no se han publicado evaluaciones de calidad.
- Solo cubre el par inglés-portugués; no admite otros idiomas.
- Riesgo de alucinación y errores de traducción inherente a los modelos Marian, especialmente en textos técnicos o fuera de dominio.
- La licencia CC-BY-4.0 exige atribución al autor original (Jörg Tiedemann y equipo OPUS-MT / Helsinki-NLP) en usos derivados.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de validación.
- No se documentan sesgos específicos, pero al provenir de corpus OPUS pueden heredarse sesgos de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Kkauanh/autotradutor-opus-mt-en-pt
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
