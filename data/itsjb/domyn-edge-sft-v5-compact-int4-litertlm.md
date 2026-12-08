# itsJB/domyn-edge-sft-v5-compact-int4-litertlm

## Resumen

Domyn Edge SFT v5 Compact INT4 LiteRT-LM es una compilación on-device del modelo `domyn/Domyn-Edge-SFT`, publicada por el usuario itsJB y empaquetada en formato `.litertlm` para el runtime LiteRT-LM de Google AI Edge. No se trata de un modelo entrenado desde cero, sino de una cuantización post-entrenamiento a INT4 (con embeddings en INT8) de los pesos SFT ya publicados, pensada para ejecutarse de forma totalmente offline en dispositivos Android y CPUs de escritorio.

El bundle resultante ocupa 2,35 GiB por fichero y está diseñado para funcionar en un teléfono Android de 8 GB de RAM con Snapdragon 8 Gen 2 usando el backend de CPU. Es un artefacto en estado release-candidate: el backend GPU no funciona todavía, el contexto está limitado a 2.048 tokens, el modo de razonamiento está desactivado y no soporta tool calling.

Su relevancia radica en que demuestra la viabilidad de desplegar modelos conversacionales multilingües (inglés, italiano, español, francés y alemán) en hardware móvil de gama alta, con una licencia Apache 2.0 que permite uso comercial. La contrapartida es una pérdida medible de calidad frente a los pesos BF16 originales: aproximadamente 4-5 puntos en GSM8K y 5,5 puntos en IFEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Domyn-Edge-SFT), pesos decodificador INT4 y embeddings INT8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens (tamaño de KV cache con el que se exportaron los bundles) |
| Tipos de cuantizacion | INT4 (pesos del decodificador) + INT8 (embeddings), cómputo entero de rango dinámico |
| Idiomas soportados | en, it, es, fr, de |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM con plantilla de chat embebida); runtime LiteRT-LM 0.19.1 |

## Arquitectura y entrenamiento

El bundle es una cuantización post-entrenamiento de los pesos SFT de `domyn/Domyn-Edge-SFT` (commit `bfdad89`). No hubo entrenamiento adicional para generar estos ficheros: se aplicó cuantización INT4 sobre los pesos del decodificador con cómputo entero de rango dinámico, donde el runtime cuantiza las activaciones en tiempo de ejecución para las multiplicaciones matriciales, y se mantuvieron los embeddings en INT8. La plantilla de chat va embebida en el bundle, de modo que el usuario no necesita formatear los prompts manualmente.

La arquitectura subyacente corresponde al modelo base Domyn-Edge-SFT, del que esta ficha no dispone de detalles estructurales adicionales (número de parámetros, composición del dataset de entrenamiento, uso de RLHF/DPO) más allá de lo indicado en la model card. La innovación técnica destacable de este artefacto es el propio pipeline de conversión a LiteRT-LM, que permite ejecutar el modelo en Android mediante Google AI Edge Gallery, la CLI `litert_lm_main` o la API de Python de LiteRT-LM. La versión recomendada, `domyn-edge-sft-int4-fixed.litertlm`, corrige un token de inicio duplicado presente en el bundle anterior `v5-compact`.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, italiano, español, francés y alemán.
- Razonamiento y respuesta a preguntas generales (evaluado con PIQA).
- Seguimiento de instrucciones (evaluado con IFEval).
- Razonamiento matemático de nivel básico (evaluado con GSM8K).
- Ejecución totalmente offline en dispositivo, sin conexión de red.
- Plantilla de chat embebida que gestiona el formato de las conversaciones y admite un mensaje de sistema adicional tras la identidad integrada.
- Modo de razonamiento (thinking) desactivado en esta compilación.
- Tool calling / function calling no soportado.
- Sin capacidades de visión ni audio.

## Casos de uso

- Asistente conversacional offline en Android: el bundle se importa en Google AI Edge Gallery y funciona en modo avión, lo que lo hace adecuado para escenarios con conectividad limitada o requisitos de privacidad en los que los datos no deben salir del dispositivo.
- Aplicaciones móviles de productividad con asistente integrado: mediante la API de Python de LiteRT-LM o la CLI `litert_lm_main`, un desarrollador puede embeber el modelo en una app Android para tareas de redacción, resumen o reescritura de textos cortos, siempre que las peticiones quepan en los 2.048 tokens de contexto.
- Atención al cliente en kioscos o terminales sin red: conversaciones de pocos turnos con contexto corto, donde la ventana de 2.048 tokens es suficiente para un diálogo acotado y la latencia local evita dependencias de servidor.
- Traducción y asistencia multilingüe ligera entre los cinco idiomas soportados (en, it, es, fr, de) en entornos de escritorio con CPU, usando el runtime LiteRT-LM 0.19.1.
- Prototipado e investigación en eficiencia de modelos: el repositorio incluye todo lo necesario para reconstruir los bundles, lo que permite reproducir el pipeline de cuantización y estudiar la degradación de calidad INT4 frente a BF16 en tareas concretas.
- Evaluación de despliegue on-device en pipelines de CI: la CLI de Android y la API de Python permiten automatizar pruebas de humo del modelo en dispositivos reales antes de integrarlo en un producto.
- Educación y demos técnicas: el tamaño de 2,35 GiB y el funcionamiento en CPU lo hacen manejable para talleres y demostraciones de inferencia local sin infraestructura de GPU.

## Benchmarks y rendimiento

La model card proporciona comparaciones del bundle INT4 frente a sus propios pesos BF16, pero no publica cifras absolutas por benchmark en la información disponible. Los datos relativos son los siguientes:

| Benchmark | Diferencia INT4 vs BF16 |
|---|---|
| GSM8K | pierde aproximadamente 4-5 puntos |
| IFEval | pierde aproximadamente 5,5 puntos |
| PIQA | sin cambios (nivel) |

No se han publicado resultados absolutos de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el bundle ocupa 2,35 GiB; la primera carga escribe una caché de pesos de tamaño similar en disco, por lo que se recomienda disponer de al menos 5-6 GB libres entre memoria y almacenamiento.
- Dispositivos probados: CPU de escritorio y teléfono Android con 8 GB de RAM, Snapdragon 8 Gen 2 y backend de CPU.
- Backend GPU: no funciona todavía en esta versión.
- Cabe en GPU de consumo, pero el runtime objetivo es CPU de dispositivo; no se documentan requisitos de GPU dedicada.
- Opciones de despliegue: Google AI Edge Gallery en Android, CLI `litert_lm_main` (arm64) y API de Python de LiteRT-LM 0.19.1.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| itsJB/domyn-edge-sft-v5-compact-int4-litertlm | no disponible | 2.048 tokens | `.litertlm` (INT4/INT8) | Apache 2.0 | Hugging Face, 54 descargas |
| domyn/Domyn-Edge-SFT (modelo base) | no disponible | no disponible | safetensors (BF16) | Apache 2.0 | Hugging Face |
| Alternativas on-device comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos on-device comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Estado release-candidate: probado en CPU de escritorio y en un Android concreto (8 GB RAM, Snapdragon 8 Gen 2); el backend GPU no funciona.
- Contexto limitado a 2.048 tokens. Google AI Edge Gallery usa por defecto 4.096 tokens, superior a la KV cache exportada, lo que puede provocar respuestas incorrectas en prompts largos; debe ajustarse a 2.048 o menos.
- Modo de razonamiento desactivado y tool calling no soportado.
- Pérdida de calidad frente a BF16: aproximadamente 4-5 puntos en GSM8K y 5,5 puntos en IFEval.
- La decodificación greedy (`top_k=1`), usada en los benchmarks, puede entrar en bucles de repetición en respuestas largas; se recomienda usar los parámetros del sampler del modelo base (top_k=20, top_p=0.95, temperature=1.0).
- Riesgo de alucinación inherente a los modelos generativos, no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero el artefacto hereda las limitaciones del modelo base.
- El bundle anterior `v5-compact` contiene un token de inicio duplicado; debe usarse `domyn-edge-sft-int4-fixed.litertlm`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itsJB/domyn-edge-sft-v5-compact-int4-litertlm
- Modelo base: https://huggingface.co/domyn/Domyn-Edge-SFT
- Commit del checkpoint fuente: https://huggingface.co/domyn/Domyn-Edge-SFT/tree/bfdad8935eede2977b2293b9754597529b21e55c
- Configuración de generación del modelo base: https://huggingface.co/domyn/Domyn-Edge-SFT/blob/bfdad8935eede2977b2293b9754597529b21e55c/generation_config.json
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Instrucciones de compilación y ejecución de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/blob/main/docs/getting-started/build-and-run.md
