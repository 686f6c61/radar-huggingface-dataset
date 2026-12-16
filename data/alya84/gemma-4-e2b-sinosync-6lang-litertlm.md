# alya84/gemma-4-e2b-sinosync-6lang-litertlm

## Resumen

Gemma 4 E2B SinoSync 6-Lang es un ajuste fino del modelo base `google/gemma-4-E2B-it` de Google, desarrollado por el usuario alya84, orientado específicamente a traducción automática entre seis idiomas: malayo (ms), inglés (en), chino simplificado (zh-CN), japonés (ja), coreano (ko) y árabe (ar). El ajuste cubre los 30 pares de traducción dirigidos posibles entre estos idiomas y tres registros distintos (estándar, coloquial y empresarial).

El modelo se distribuye en formato LiteRT-LM, el formato de Google para despliegue optimizado en dispositivos, en dos variantes: una solo texto (2,64 GB) y otra multimodal completa (3,12 GB) con codificadores de visión y audio. Su relevancia radica en ofrecer un traductor multilingüe compacto y desplegable en local, derivado de un modelo Gemma de generación E2B, con cuantización dinámica W4B32/W8 para reducir el peso en memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 E2B-it); no se detalla si es denso o MoE |
| Parametros totales | No disponible (la nomenclatura E2B sugiere ~2.000 millones efectivos, sin confirmar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `dynamic_wi4b32_afp32` (variante texto), `dynamic_wi8_afp32` en codificadores de visión y audio (variante multimodal) |
| Idiomas soportados | ms, en, zh-CN, ja, ko, ar |
| Licencia | Gemma |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y ha sido ajustado (fine-tuning) para cubrir los 30 pares de traducción dirigidos entre los seis idiomas indicados, con tres registros: estándar, coloquial y empresarial. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO durante el ajuste.

Como innovación técnica destacable, el autor exporta el modelo a LiteRT-LM con cuantización dinámica, generando dos artefactos: uno solo texto que omite las torres de visión y audio (`dynamic_wi4b32_afp32`), y otro multimodal completo que mantiene los codificadores de visión y audio (`dynamic_wi8_afp32`). Esta separación permite elegir entre un despliegue más ligero y uno con capacidades multimodales.

## Capacidades

- Traducción automática entre los 30 pares dirigidos de ms, en, zh-CN, ja, ko y ar.
- Control de registro: estándar, coloquial y empresarial.
- Generación de texto (variante texto) y procesamiento multimodal con visión y audio (variante multimodal).
- Capacidades heredadas del modelo base Gemma 4 E2B-it (razonamiento, código, matemáticas, tool calling, agentes), si bien la model card no las detalla de forma explícita para este ajuste.
- Capacidades multilingües limitadas a los seis idiomas declarados.

## Casos de uso

- Traducción multilingüe en local: el modelo cubre los 30 pares entre seis idiomas, adecuado para aplicaciones que necesitan traducción sin conexión entre malayo, inglés, chino, japonés, coreano y árabe.
- Atención al cliente multilingüe: permite responder en el registro coloquial o empresarial según el contexto de la conversación.
- Traducción de documentación empresarial: el registro business facilita la localización de textos corporativos entre los idiomas soportados.
- Despliegue en dispositivos: al estar en formato LiteRT-LM, puede integrarse en aplicaciones móviles o edge con inferencia local.
- Traducción de contenido audiovisual: la variante multimodal con codificadores de audio y visión permite procesar entradas que incluyan audio o imagen.
- Localización de interfaces y aplicaciones: traducción de cadenas de texto entre los seis idiomas con control de registro.
- Procesamiento de contenido multimodal: la variante completa puede manejar entradas de imagen y audio además de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de los ficheros (2,64 GB en texto, 3,12 GB en multimodal) da una cota inferior del espacio en disco y memoria necesario.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el formato LiteRT-LM está orientado a dispositivos y edge.
- Opciones de despliegue: LiteRT-LM (formato nativo del modelo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparativas con otros modelos, y no se dispone de datos de rendimiento de alternativas en la información suministrada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: inherente a los modelos generativos; no se documenta evaluación específica para este ajuste.
- Limitaciones de contexto o idioma: el soporte multilingüe se restringe a los seis idiomas declarados (ms, en, zh-CN, ja, ko, ar); no se especifica la longitud de contexto.
- Restricciones de licencia: licencia Gemma, con las condiciones y restricciones de uso comercial que establece dicha licencia.
- Caveats para producción: no se han publicado benchmarks ni evaluaciones de calidad de traducción; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria. La model card no detalla el dataset de entrenamiento ni el proceso de ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/alya84/gemma-4-e2b-sinosync-6lang-litertlm
