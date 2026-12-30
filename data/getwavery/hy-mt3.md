# getwavery/hy-mt3

## Resumen

Hy-MT3 1.8B es un modelo de traduccion automatica neuronal desarrollado por Tencent Hunyuan, distribuido originalmente en formato original y reempaquetado aqui en GGUF por el usuario getwavery. Resuelve el problema de traduccion multilingue de texto con un modelo compacto de 1.791 mil millones de parametros, pensado para ejecutarse en hardware modesto y para integrarse en pipelines de procesamiento de lenguaje natural donde el coste de inferencia y la latencia importan.

La ficha corresponde a la cuantizacion Q4_K_M publicada por getwavery, que es una copia sin modificar del GGUF oficial de Tencent (commit 02969629feae). El modelo base esta bajo licencia Apache 2.0, lo que permite uso comercial, modificacion y redistribucion sin restricciones adicionales. Su relevancia actual radica en que ofrece traduccion de calidad en un tamano que cabe en GPUs de consumo y en CPU con cuantizacion de 4 bits, con una huella de disco de aproximadamente 1,3 GB.

No hay informacion publicada sobre la arquitectura interna, la longitud de contexto, los idiomas soportados ni los datos de entrenamiento en la documentacion disponible; los apartados correspondientes lo indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.791.080.448 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base tencent/Hy-MT3-1.8B en la documentacion disponible: no se especifica si usa transformer dense, MoE, SSM o una arquitectura hibrida, ni el numero de capas, dimensiones o cabezas de atencion. Tampoco se detalla la longitud maxima de contexto ni los metodos de decodificacion.

Respecto al entrenamiento, no hay datos sobre el numero de tokens, la composicion del corpus, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa. La unica informacion tecnica relevante es que la cuantizacion Q4_K_M se genero con imatrix (matriz de importancia) y que, segun la model card, los pesos cuantizados a 4 bits pueden traducir de forma distinta a los pesos originales. El archivo distribuido por getwavery es una copia sin modificar del GGUF oficial de Tencent.

## Capacidades

- Traduccion automatica de texto entre idiomas (pipeline_tag: translation).
- Generacion de texto conversacional, segun el tag "conversational" del repositorio.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que permite servirlo mediante APIs compatibles con el formato de inferencia estandar.
- Ejecucion en formato GGUF, compatible con motores de inferencia local como llama.cpp u Ollama.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues detalladas (lista de idiomas): no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Traduccion de documentacion tecnica en local: el modelo puede traducir guias, README y manuales en un portatil o estacion de trabajo sin GPU dedicada, gracias a su cuantizacion Q4_K_M de unos 1,3 GB y a su licencia Apache 2.0, que permite uso comercial sin friccion.
- Internacionalizacion de aplicaciones web: integrar el modelo en un pipeline de CI/CD para traducir ficheros de recursos (JSON de i18n) de forma automatizada antes de cada release, reduciendo la dependencia de APIs externas de traduccion.
- Procesamiento por lotes de corpus multilingues: ejecutar traduccion masiva de textos (articulos, reviews, tickets) en servidores CPU o GPU modestas usando llama.cpp, con coste marginal cero por peticion.
- Atencion al cliente multilingue: desplegar el modelo como servicio de traduccion en tiempo real entre el agente y el usuario, alojado en infraestructura propia para cumplir requisitos de privacidad de datos.
- Traduccion de subtitulos y transcripciones: procesar ficheros SRT o VTT en un flujo de trabajo local, donde la latencia de un modelo de 1,8 B es compatible con el procesamiento secuencial de miles de segmentos.
- Prototipado rapido de investigacion en traduccion neuronal: usar el modelo como linea base ligera bajo Apache 2.0 para experimentos de evaluacion comparativa o fine-tuning, sin las restricciones de licencia de modelos como Llama o Gemma.
- Traduccion integrada en editores o herramientas de escritorio: al ser un GGUF de 1,3 GB, puede empotrarse en aplicaciones de escritorio con llama.cpp como backend para traducir selecciones de texto sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 1,3 GB de pesos mas overhead de contexto; en la practica, entre 1,5 y 2,5 GB segun la longitud de contexto configurada.
- Cabe en GPUs de consumo: si, en cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090), asi como en GPUs integradas con memoria unificada.
- Tambien ejecutable solo en CPU: el tamano de 1,8 B en Q4_K_M es adecuado para inferencia en CPU con llama.cpp, aunque con throughput menor.
- GPUs de datacenter recomendadas para alto rendimiento: A100, H100 o L40S si se necesita servir muchas peticiones concurrentes.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (si se convierte o se usa el modelo original en safetensors), TGI, y endpoints compatibles (el repo incluye el tag endpoints_compatible).
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de contexto de Hy-MT3 1.8B que permitan una comparativa cuantitativa fiable con alternativas de traduccion como NLLB-200, M2M-100 o modelos de traduccion de la familia Seamless. La siguiente tabla recoge solo los datos verificables disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| Hy-MT3 1.8B (getwavery GGUF) | 1,791 mil millones | no disponible | Apache 2.0 | GGUF (Q4_K_M) | no disponible |
| NLLB-200 | no disponible en esta ficha | no disponible | CC-BY-NC 4.0 | safetensors | no disponible |
| M2M-100 | no disponible en esta ficha | no disponible | MIT | safetensors | no disponible |

## Limitaciones y advertencias

- La model card advierte explicitamente de que los pesos cuantizados a 4 bits (Q4_K_M) pueden traducir de forma distinta a los pesos originales en precision completa; para evaluaciones de calidad conviene comparar contra el modelo base tencent/Hy-MT3-1.8B.
- No hay informacion publicada sobre sesgos, idiomas cubiertos ni calidad por par de idiomas; no se puede garantizar el comportamiento en idiomas de baja resource.
- Riesgo de alulcinacion en traduccion: no cuantificado en la documentacion; los modelos de traduccion neuronal pueden omitir, repetir o inventar segmentos en entradas largas o ruidosas.
- Longitud de contexto desconocida: no se puede planificar el truncado ni el chunking sin consultar la documentacion del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar el aviso de licencia y la atribucion a Tencent Hunyuan.
- El repositorio es un reempaquetado de terceros (getwavery); para produccion conviene verificar la integridad del archivo frente al GGUF oficial de Tencent (commit 02969629feae).
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/getwavery/hy-mt3
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- GGUF oficial de Tencent: https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF/tree/02969629feae5b30a9c084179517a5de188f8862
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
