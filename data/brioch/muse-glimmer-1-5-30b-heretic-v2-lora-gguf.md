# Brioch/Muse-Glimmer-1.5-30B-heretic-v2-lora-gguf

## Resumen

Muse-Glimmer-1.5-30B-heretic-v2-lora-gguf es una adaptación LoRA en formato GGUF publicada por el usuario Brioch sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. Se trata de una variante "abliterated" (también etiquetada como decensored o uncensored), es decir, un adapter que modifica el comportamiento de rechazo del modelo base mediante técnicas de abliteration, un procedimiento que identifica y suprime direcciones de activación asociadas a la negativa a responder.

El repositorio es un derivado de meepen/Muse-Glimmer-1.5-30B-heretic-v2-lora, convertido a GGUF para su uso en llama.cpp. El tamaño del repositorio es de 0,1 GB, lo que confirma que se trata únicamente del adapter y no de los pesos completos del modelo base de 30B parámetros, que deben descargarse por separado.

Su relevancia es limitada y de nicho: interesa a desarrolladores que quieran ejecutar el modelo base con llama.cpp aplicando el LoRA de abliteration, con soporte declarado para inglés, francés, italiano, japonés, coreano y ruso bajo licencia MIT. El recuento de descargas es de 141 y no tiene likes, lo que indica una adopción muy baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base; detalles no disponibles) |
| Parametros totales | 30B en el modelo base; el adapter LoRA no declara su propio recuento |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados) |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | MIT |
| Formato de pesos | GGUF (adapter LoRA); el modelo base en safetensors/PEFT |

## Arquitectura y entrenamiento

El artefacto es un adapter LoRA (library_name: peft) sobre el modelo meta-models/Muse-Glimmer-1.5-30B, convertido a GGUF para inferencia con llama.cpp. No se dispone de información sobre la arquitectura interna del modelo base (tipo de atención, número de capas, dimensiones ocultas) ni sobre el dataset de entrenamiento, el número de tokens utilizados o si hubo fases de RLHF o DPO.

La innovación técnica declarada es la abliteration: se aplica un LoRA entrenado para suprimir las direcciones de activación responsables de los rechazos, lo que produce un modelo "heretic" o "uncensored". El autor original del LoRA es meepen; Brioch únicamente publica la conversión a GGUF. No se documenta el método exacto de abliteration, el número de capas intervenidas ni el impacto medido sobre capacidades.

## Capacidades

- Generación de texto en seis idiomas declarados: inglés, francés, italiano, japonés, coreano y ruso.
- Comportamiento "uncensored": el adapter reduce o elimina las negativas del modelo base ante solicitudes que este rechazaría.
- Integración con llama.cpp mediante formato GGUF y con el ecosistema PEFT/transformers en su versión original.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.
- Modo de razonamiento explícito: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el adapter permite estudiar cómo varía la tasa de rechazo del modelo base tras la abliteration, comparando respuestas con y sin el LoRA en un mismo prompt.
- Evaluación de robustez de filtros: útil para probar si los sistemas de moderación de una aplicación detectan contenido generado por un modelo sin salvaguardas y calibrar capas adicionales de filtrado.
- Generación creativa sin restricciones en entornos controlados: escritura de ficción con temáticas sensibles en un entorno local aislado, aprovechando la ejecución con llama.cpp sin dependencia de servicios en la nube.
- Experimentación con adapters LoRA en llama.cpp: sirve como ejemplo práctico de cómo cargar un adapter GGUF sobre un modelo base de 30B y medir el impacto en latencia y calidad.
- Desarrollo de pipelines multilingües de nicho: para casos que requieran japonés, coreano o ruso junto con inglés, el adapter hereda el soporte multilingüe declarado del modelo base.
- Benchmarking de cuantizaciones GGUF: al ser un adapter pequeño (0,1 GB), permite comparar distintos niveles de cuantización del modelo base sin volver a descargar el adapter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base de 30B y de la cuantización elegida; no se proporcionan cifras en la información disponible. Como referencia general, un modelo de 30B en GGUF Q4 suele requerir del orden de 18-20 GB de VRAM, pero este dato no está confirmado para este modelo concreto.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 30B en cuantizaciones bajas podría caber en GPUs de 24 GB, pero no hay datos que lo verifiquen para este artefacto.
- Opciones de despliegue: llama.cpp (formato GGUF, propósito declarado del repositorio), PEFT/transformers y vLLM para la versión LoRA original.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Brioch/Muse-Glimmer-1.5-30B-heretic-v2-lora-gguf | 30B (base) | No disponible | MIT | GGUF (adapter) | Variante abliterated en GGUF para llama.cpp |
| meepen/Muse-Glimmer-1.5-30B-heretic-v2-lora | 30B (base) | No disponible | No disponible | PEFT/LoRA | Origen del adapter; sin conversión GGUF |
| meta-models/Muse-Glimmer-1.5-30B | 30B | No disponible | No disponible | No disponible | Modelo base sin modificar |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- La abliteration puede degradar capacidades del modelo base (razonamiento, coherencia, seguimiento de instrucciones); no se documenta ninguna evaluación al respecto.
- Riesgo elevado de generar contenido dañino o inapropiado: el propósito explícito del adapter es eliminar los rechazos, por lo que no debe desplegarse en aplicaciones orientadas al público sin filtros adicionales.
- Sesgos conocidos: no disponibles; al heredar los del modelo base, no se han medido.
- El repositorio solo contiene el adapter (0,1 GB); es imprescindible descargar el modelo base de 30B por separado, y no se especifica la versión exacta compatible.
- No hay información sobre la longitud de contexto efectiva ni sobre el impacto del LoRA en ella.
- Licencia MIT declarada, pero el modelo base puede tener condiciones adicionales no reflejadas en este repositorio.
- Adopción muy baja (141 descargas, 0 likes) y sin documentación técnica detallada; no se recomienda para producción sin validación propia.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Brioch/Muse-Glimmer-1.5-30B-heretic-v2-lora-gguf
- Adapter LoRA original: https://huggingface.co/meepen/Muse-Glimmer-1.5-30B-heretic-v2-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
