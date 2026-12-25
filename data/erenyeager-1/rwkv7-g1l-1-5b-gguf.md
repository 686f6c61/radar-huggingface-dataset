# erenyeager-1/RWKV7-G1l-1.5B-GGUF

## Resumen
RWKV7-G1l-1.5B-GGUF es una cuantización en formato GGUF del modelo base RWKV-7 "Goose" de 1.527.799.808 parámetros, publicada por el usuario erenyeager-1 a partir del checkpoint original de BlinkDL (rwkv7-g1l-1.5b, contexto declarado de 34.304 tokens). RWKV-7 es una arquitectura causal de lenguaje recurrente y sin atención: sustituye la caché KV de crecimiento lineal por un estado recurrente de tamano constante, lo que implica un coste de inferencia por token constante independientemente de la longitud de la secuencia.

El objetivo de esta publicación es facilitar la inferencia local en llama.cpp y Ollama (requiere Ollama 0.33.2 o superior para soporte RWKV-7), ofreciendo cinco ficheros con distintos niveles de cuantización (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y FP16). Es relevante porque permite ejecutar un modelo multilingue de 1,5B con contexto muy largo declarado (34.304 tokens) en hardware de consumo, sin el crecimiento de memoria asociado a la caché de atención.

Se trata de un modelo base, no de un asistente alineado para instrucciones: la model card advierte explícitamente de que, aunque incluye una plantilla de chat Jinja embebida en `tokenizer.chat_template` para una interfaz conversacional, puede no seguir instrucciones de forma consistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente, sin atención; causal LM) |
| Parametros totales | 1.527.799.808 (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 34.304 tokens (valor configurado en `Modelfile.ollama`; el fichero de origen se llama ctx34304) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, FP16 |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (y `.pth` en el repositorio base BlinkDL/rwkv7-g1) |

Detalle de ficheros del repositorio:

| Fichero | Tamano | Notas |
|---|---:|---|
| rwkv7-g1l-1.5b-Q4_K_M.gguf | 0.95 GiB | Opción de descarga reducida |
| rwkv7-g1l-1.5b-Q5_K_M.gguf | 1.09 GiB | Intermedia entre Q4 y Q6 |
| rwkv7-g1l-1.5b-Q6_K.gguf | 1.24 GiB | Opción por defecto en Ollama para 1,5B |
| rwkv7-g1l-1.5b-Q8_0.gguf | 1.58 GiB | Mayor cuantización del repo |
| rwkv7-g1l-1.5b-20261031-ctx34304-FP16.gguf | 2.87 GiB | Pesos mayoritariamente F16 |

Tamano total del repositorio: 8,3 GB. El checkpoint original `.pth` (BlinkDL/rwkv7-g1) ocupa 3.055.444.605 bytes con SHA-256 `b0753acefe6c9ea0b4e2e9d60a3c2faa76d712a1d607db187301aae13dadff41`. Los hashes SHA-256 de cada GGUF están publicados en la model card para verificación con `sha256sum` o `Get-FileHash`.

## Arquitectura y entrenamiento
RWKV-7 ("Goose") es un modelo de lenguaje causal recurrente sin mecanismo de atención. Mantiene un estado recurrente de tamano constante en lugar de una caché KV que crece con la secuencia previa. Esta propiedad da al modelo un estado de tamano fijo y un trabajo de inferencia constante por token generado, manteniendo el entrenamiento paralelizable. La model card precisa que la propiedad de estado fijo describe el estado de secuencia de la arquitectura: el uso total de memoria depende además de los pesos seleccionados, el runtime, la configuración de contexto, el tamano de lote y el backend de hardware.

`G1l` identifica la revisión del checkpoint. Los ficheros GGUF incluyen una plantilla de chat Jinja validada en `tokenizer.chat_template`, que Ollama y llama.cpp leen directamente; la model card recomienda no definir un `TEMPLATE` externo en Ollama para no sobrescribir esa fuente de verdad. No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, ni sobre uso de RLHF o DPO.

## Capacidades
- Generación de texto causal autoregresiva en 12 idiomas declarados (inglés, chino, francés, español, alemán, portugués, ruso, italiano, japonés, coreano, vietnamita y árabe).
- Interfaz conversacional mediante plantilla de chat embebida en el GGUF, con modos "thinking" y "non-thinking" (la model card indica que el renderizado de la plantilla se validó en ambos modos).
- Razonamiento multi-turno con memoria recurrente de estado constante, lo que evita el crecimiento de memoria por turnos.
- Ejecución en local con Ollama (>= 0.33.2) y llama.cpp gracias al formato GGUF.
- Contexto configurado de 34.304 tokens.
- Modelo base: capacidades de seguimiento de instrucciones limitadas y no garantizadas, según la advertencia de la model card.
- No se declara soporte de tool calling, function calling, visión, audio ni agentes en la información disponible.

## Casos de uso
- Procesado de documentos largos en local: con 34.304 tokens de contexto configurados y estado recurrente constante, el modelo puede resumir o continuar documentos extensos sin que la memoria de la caché crezca con la longitud de la entrada.
- Generación de texto en entornos con recursos limitados: las cuantizaciones Q4_K_M (0,95 GiB) y Q6_K (1,24 GiB) permiten desplegar el modelo en equipos sin GPU dedicada o con VRAM reducida.
- Experimentación en investigación sobre arquitecturas recurrentes: RWKV-7 permite estudiar alternativas a la atención con inferencia de coste constante por token, útil para comparativas de eficiencia frente a transformers.
- Aplicaciones multilingues de generación libre: cobertura declarada de 12 idiomas, incluyendo español, permite pruebas de generación y análisis lingüístico sin modelos de mayor tamano.
- Continuación de texto y completado en dominios específicos tras ajuste fino: al ser un modelo base, sirve como punto de partida para fine-tuning con datos propios.
- Chat local experimental: la plantilla Jinja embebida permite usar el modelo como interfaz conversacional en Ollama, con la advertencia de que el seguimiento de instrucciones no está garantizado.
- Prototipado de tuberías de inferencia con llama.cpp/Ollama: útil para integrar un LM de 1,5B en scripts locales, APIs compatibles con endpoints y demostraciones autocontenidas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,95-1,3 GiB para Q4_K_M/Q6_K y 1,6 GiB para Q8_0; el fichero FP16 ocupa 2,87 GiB en disco. La model card advierte de que el tamano del fichero no garantiza el uso total de RAM o VRAM.
- La advertencia de la model card: el uso total de memoria depende de los pesos, el runtime, la configuración de contexto (34.304 tokens en la configuración de referencia), el tamano de lote y el backend de hardware.
- Cabe en GPU de consumo: con cuantizaciones Q4_K_M a Q8_0 es viable en GPUs con 4-8 GB de VRAM; no se proporcionan nombres concretos de GPU recomendadas en la información disponible.
- Opciones de despliegue: Ollama 0.33.2 o superior (flujo formal descrito en la model card) y llama.cpp. La librería declarada en el Hub es `rwkv`. No se mencionan vLLM ni TGI.
- Configuración de referencia en Ollama: `num_ctx 34304`, `temperature 1`, `top_k 128`, `top_p 0.5`, `frequency_penalty 0.5`, `presence_penalty 0.5`, `repeat_penalty 1`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| RWKV7-G1l-1.5B-GGUF (esta ficha) | RWKV-7 recurrente sin atención | 1,5B | 34.304 tokens (configurado) | Apache-2.0 | GGUF / Ollama, llama.cpp |
| BlinkDL/rwkv7-g1l-1.5b-20261031-ctx34304 | RWKV-7 recurrente sin atención | 1,5B | 34.304 tokens (según nombre y checkpoint) | Apache-2.0 (según repo base) | `.pth` (checkpoint original) |
| Otros modelos 1,5B con atención | Transformer | ~1,5B | no disponible | no disponible | no disponible |

Nota: la información disponible solo permite comparar esta cuantización con su checkpoint base; no se han aportado datos de modelos alternativos de la misma categoría (parámetros, contexto, rendimiento o licencia) de fuentes verificadas. Los resultados de benchmarks comparativos no están disponibles.

## Limitaciones y advertencias
- Modelo base, no alineado para instrucciones: la model card advierte de que puede no seguir instrucciones de forma consistente, pese a la plantilla de chat embebida.
- Riesgo de alucinación: al ser un modelo base de 1,5B, la generación puede producir contenido factualmente incorrecto o incoherente; no se han publicado evaluaciones de fiabilidad.
- Sesgos conocidos: no se ha documentado información sobre sesgos en la model card.
- Idiomas: cobertura declarada de 12 idiomas; la calidad relativa entre ellos no está documentada.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y avisos de la licencia; la model card incluye el texto de la licencia en el `Modelfile`.
- Uso en producción: el estado recurrente de tamano constante puede traer limitaciones específicas en la recuperación de información muy concreta de posiciones lejanas del contexto; la model card aclara que la propiedad de estado fijo no implica un uso de memoria total fijo.
- Integridad de ficheros: conviene verificar el SHA-256 de cada GGUF descargado; la model card también advierte de que un `TEMPLATE` externo en Ollama sobrescribiría la plantilla Jinja embebida.
- Versión de Ollama: se requiere Ollama 0.33.2 o superior para el soporte RWKV-7; versiones anteriores podrían no cargar correctamente el modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicación sin validación por la comunidad en la información disponible.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/erenyeager-1/RWKV7-G1l-1.5B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint original: https://huggingface.co/BlinkDL/rwkv7-g1/blob/11e3c50128e479898eee79c48831a95cf3e21d91/rwkv7-g1l-1.5b-20261031-ctx34304.pth
- Paper RWKV-7: https://arxiv.org/abs/2503.14456
- GitHub RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Sitio web RWKV: https://www.rwkv.com/
- Documentación CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
