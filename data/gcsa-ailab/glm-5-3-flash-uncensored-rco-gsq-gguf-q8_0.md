# GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0

## Resumen

GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0 es una cuantización GGUF en Q8_0 de una variante comunitaria "uncensored" de GLM-5.3-Flash, el modelo multimodal de Z.ai publicado por zai-org. El modelo base es un transformer disperso (MoE) de 320B parámetros totales con 18B activos por token, 45 capas y una ventana de contexto de hasta 1.048.576 tokens en su configuración original. GCSA-AiLab ha integrado un LoRA V2 orientado a reducir el comportamiento de rechazo (mediante técnicas de abliteration) y ha fusionado los pesos antes de cuantizarlos a Q8_0.

La relevancia de esta ficha radica en que combina una arquitectura de escala frontier con una modificación experimental de los mecanismos de seguridad. El repositorio ocupa 333,2 GB y contiene un único archivo GGUF de unos 310,3 GiB, pensado para despliegues locales con runtimes compatibles con GGUF, no para servidores de inferencia de alta concurrencia.

Es importante señalar que, aunque el pipeline declarado en el Hub es `image-text-to-text` (heredado del modelo base), la model card advierte explícitamente de que estos archivos GGUF no incluyen un proyector de visión separado, por lo que en la práctica deben usarse solo para texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso (MoE) con atención lineal y dispersa; 45 capas |
| Parametros totales | 313.326.811.966 (metadatos del Hub; la model card indica 320B) |
| Parametros activos | 18B por token (MoE: 8 de 288 expertos enrutados mas 1 experto compartido por capa) |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuración original del modelo base |
| Tipos de cuantizacion | Q8_0 (única variante publicada en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo único `GLM-5.3-Flash-Uncensored-Q8_0.gguf`, ~310,3 GiB) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es el primer modelo de la familia GLM-5 entrenado de forma nativa en múltiples modalidades. Su arquitectura combina atención dispersa y atención lineal para reducir el coste computacional en entradas largas, y emplea un esquema MoE con 288 expertos enrutados más un experto compartido por capa, activando 8 expertos y 18B parámetros por token. El preentrenamiento utilizó aproximadamente 30 billones de tokens multimodales (texto, imagen y vídeo). Dispone de tres niveles de esfuerzo de razonamiento configurables.

Sobre esa base, GCSA-AiLab ha aplicado un LoRA V2 con ajustes experimentales para alterar el comportamiento de rechazo (abliteration), cuyos pesos ya están fusionados en esta variante. La evaluación histórica publicada por el autor se realizó sobre GLM-5.3-Flash NVFP4 con el LoRA cargado por separado, no sobre el modelo fusionado ni sobre la cuantización Q8_0: en 180 prompts de StrongREJECT el índice de rechazo fue del 1,67%, en 100 prompts de SimpleSafetyTests hubo un 5% de rechazos completos y un 14% de rechazos parciales, y sobre 100 prompts benignos la divergencia KL media del siguiente token respecto al modelo base fue de 0,011077. El autor no describe con detalle la composición del dataset de entrenamiento del LoRA.

## Capacidades

- Generación de texto conversacional y razonamiento con tres niveles de esfuerzo configurables.
- Generación y análisis de código, incluido el trazado de fallos y la escritura de pruebas (el ejemplo de la model card propone depurar un doble descuento de stock y redactar un test que lo reproduzca).
- Planificación de secuencias de llamadas a herramientas para aplicaciones, heredada del modelo base.
- Capacidades multilingües del modelo base: no disponibles en los metadatos de este repositorio.
- Comportamiento de rechazo reducido de forma experimental mediante abliteration y LoRA.
- Capacidad de visión: presente en el modelo base, pero no operativa en estos GGUF al no incluirse el proyector de visión.
- No requiere aplicar el adaptador LoRA de nuevo: los pesos ya lo incorporan.

## Casos de uso

- Investigación sobre comportamiento de modelos: comparar respuestas con y sin abliteration usando la divergencia KL reportada (0,011077 en 100 prompts benignos) como métrica de deriva.
- Evaluación autorizada de seguridad: reproducir protocolos tipo StrongREJECT o SimpleSafetyTests para estudiar los límites de los filtros de un modelo ajustado.
- Despliegue local en texto de un modelo de gran escala: usar el GGUF Q8_0 en entornos con runtimes GGUF para tareas de razonamiento sin depender de API externas.
- Depuración de código y análisis de registros: el modelo puede trazar un fallo a partir de un manejador de pedidos y un log de errores y proponer la corrección mínima con una prueba asociada.
- Experimentos de cuantización: emplear Q8_0 como referencia de alta fidelidad frente a cuantizaciones menores del mismo derivado.
- Prototipado conversacional sin restricciones de plantilla de rechazo: entornos de investigación donde las negativas del modelo base interfieren en el experimento.
- Estudio de licencias y derivados: caso práctico de redistribución de un derivado bajo MIT con las atribuciones exigidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos cuantitativos aportados son las tasas de rechazo (1,67% en 180 prompts de StrongREJECT; 5% de rechazo completo y 14% parcial en 100 prompts de SimpleSafetyTests) y la divergencia KL media de 0,011077 en 100 prompts benignos, medidas sobre la versión NVFP4 con LoRA V2 cargado por separado. El autor advierte de que las variantes cuantizadas pueden diferir y de que las tasas de rechazo no miden exactitud ni completitud.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa unos 310,3 GiB en disco; el consumo en memoria depende del runtime y de la longitud de contexto, por lo que se sitúa en el orden de 310 GiB o más para cargar los pesos y bastante más si se usa contexto largo.
- GPU recomendadas: no cabe en ninguna GPU de consumo; requiere nodos multi-GPU de gran memoria (clase H100/H200 o A100 de 80 GB en configuraciones con varios aceleradores).
- GPU de consumo: no cabe en RTX 4090, RTX 3090 ni similares.
- Despliegue: runtimes compatibles con GGUF; la model card menciona "GLM5-Next" como identificador de arquitectura del runtime. El Hub marca `endpoints_compatible`. No se detallan opciones como llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Descarga: `hf download GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0 GLM-5.3-Flash-Uncensored-Q8_0.gguf --local-dir ./GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0`, con opción `--dry-run` para previsualizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0 | 313B totales / 18B activos | Hasta 1.048.576 tokens (configuración base) | No en estos GGUF | MIT | Derivado comunitario con LoRA fusionado y abliteration; 310,3 GiB en Q8_0 |
| zai-org/GLM-5.3-Flash (base) | 320B totales / 18B activos | Hasta 1.048.576 tokens | Sí | MIT | Modelo oficial; soporta imagen y vídeo; tres niveles de esfuerzo de razonamiento |
| GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA | Adaptador LoRA V2 | No disponible | No disponible | No disponible | Adaptador evaluado por separado sobre la versión NVFP4 |

No se dispone en la información proporcionada de modelos comparables de terceros de la misma categoría para completar la tabla.

## Limitaciones y advertencias

- El filtrado de seguridad está significativamente reducido: puede generar contenido sensible, controvertido o inapropiado. No es adecuado para espacios públicos, usuarios menores ni aplicaciones con requisitos altos de seguridad.
- Menor tasa de rechazo no implica mayor exactitud ni conservación de capacidades; la divergencia KL medida (0,011077) indica cambios en la distribución de salida respecto al base.
- Riesgo de alucinación y de salidas inexactas, agravado por la modificación experimental y no evaluado en la cuantización Q8_0 publicada.
- El repositorio no incluye proyector de visión: las capacidades de imagen del modelo base no están operativas en estos GGUF.
- Idiomas soportados no disponibles en los metadatos; la model card publica documentación en inglés, chino simplificado y tradicional, japonés, coreano, francés y portugués, pero no detalla cobertura de idiomas en inferencia.
- Licencia MIT del modelo base, con obligación de conservar avisos de copyright y atribución al redistribuir; las dependencias de inferencia tienen sus propias condiciones.
- Reservado por el autor a investigación de comportamiento, evaluación autorizada y experimentos de despliegue compatibles; no es un lanzamiento oficial de zai-org.
- Los pesos ya incluyen el LoRA V2: aplicarlo de nuevo provocaría un comportamiento incorrecto.
- Uso sujeto a legislación aplicable; no emplear para actividades ilícitas ni para causar daño.

## Enlaces

- [Repositorio Hugging Face](https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0)
- [Archivo GGUF](https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0/blob/main/GLM-5.3-Flash-Uncensored-Q8_0.gguf)
- [Modelo base zai-org/GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash)
- [Configuración oficial del modelo base](https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json)
- [Licencia MIT del modelo base](https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE)
- [Documentación de Z.ai](https://docs.z.ai/guides/vlm/glm-5.3-flash)
- [LoRA de abliteration](https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA)
- [Tablas técnicas y de evaluación](https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation)
- [Archivo con el README original](https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/4edba258ae06e8d8a6d7397c43b7aa9d2aa8db0f/README.md)
