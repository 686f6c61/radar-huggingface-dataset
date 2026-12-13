# AgainsTurb/LongInn-Li1-MoE-GGUF

## Resumen

LongInn Li1 es un modelo de lenguaje bilingüe (chino e inglés al 50 %) con arquitectura de mezcla de expertos dispersa (sparse MoE). Lo desarrolla el autor independiente AgainsTurb y se distribuye bajo licencia Apache 2.0. El modelo cuenta con aproximadamente 8.150 millones de parámetros totales, de los cuales solo unos 850 millones se activan por token, gracias a una capa MoE con 32 expertos y un enrutamiento top_k = 2. El checkpoint publicado en Hugging Face registra 8.788.443.136 parámetros reales en formato safetensors.

La relevancia de este lanzamiento está en su relación entre capacidad total y coste de inferencia: al activar solo el 10 % de los parámetros por token, se obtiene la expresividad de un modelo de ~8B con el coste computacional de uno de ~0.85B. El repositorio publicado contiene únicamente la cuantización GGUF Q4_K_M (4,99 GiB), pensada para ejecutarse con offload completo de GPU en tarjetas de 8 GB de VRAM mediante llama.cpp, Ollama, LM Studio o Jan.

No se dispone de información publicada sobre el dataset de entrenamiento, el número de tokens procesados, el pipeline de alineación ni resultados de benchmarks. La model card se limita a describir la arquitectura, la cuantización disponible y las instrucciones de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos dispersa (sparse MoE), 32 expertos, top_k = 2 |
| Parametros totales | 8.788.443.136 (8,79B); la model card indica ~8,15B |
| Parametros activos | ~0,85B por token |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa -c 4096, pero no se confirma como máximo) |
| Tipos de cuantizacion | Q4_K_M (única publicada) |
| Idiomas soportados | chino (zh) e inglés (en), proporción 1:1 |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el repo contiene solo la cuantización Q4_K_M) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con capas de mezcla de expertos dispersa: 32 expertos por capa MoE y enrutamiento top_k = 2, lo que activa aproximadamente 0,85B de los 8,79B parámetros totales en cada paso de inferencia. El diseño bilingüe 1:1 chino-inglés sugiere un corpus de entrenamiento equilibrado entre ambos idiomas, aunque no se ha publicado la composición del dataset, el volumen de tokens ni si se aplicaron fases de RLHF, DPO u otro tipo de alineación.

La model card no detalla innovaciones técnicas adicionales (atención lineal, decodificación especulativa, modos de razonamiento explícito, etc.). La única información operativa relevante es la configuración recomendada de muestreo: temperatura 0,6 y top_p 0,95, junto con offload completo de las 28 capas en llama.cpp.

## Capacidades

- Generación de texto bilingüe chino-inglés, con proporción de entrenamiento declarada 1:1 entre ambos idiomas.
- Razonamiento y generación de contenido general, apoyado en la capacidad total de 8,79B parámetros pese al bajo coste de activación.
- Inferencia eficiente en hardware de consumo gracias a la activación dispersa (~0,85B por token).
- Ejecución local mediante llama.cpp, Ollama, LM Studio y Jan, con soporte de servidor HTTP (llama-server) y API compatible con endpoints.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- No se documentan capacidades de código o matemáticas más allá de las genéricas de un modelo de texto.

## Casos de uso

- Asistencia conversacional bilingüe chino-inglés en local: el modelo puede mantener diálogos multi-turno en ambos idiomas sin depender de la nube, lo que resulta adecuado para entornos con requisitos de privacidad o sin conectividad.
- Despliegue en estaciones de trabajo con GPU de 8 GB: la cuantización Q4_K_M (4,99 GiB) permite offload completo de las 28 capas, habilitando prototipos de asistentes en tarjetas consumer como la RTX 3060 Ti o la RTX 4060.
- Traducción y adaptación de contenido entre chino e inglés: su entrenamiento equilibrado 1:1 lo hace apropiado para tareas de traducción bidireccional en documentación técnica o correspondencia.
- Servicio de inferencia ligero autoalojado: mediante `llama-server` se puede exponer un endpoint HTTP compatible con la API de OpenAI para integrarlo en aplicaciones existentes sin reescribir clientes.
- Experimentación con arquitecturas MoE: investigadores pueden estudiar el comportamiento de un MoE de 32 expertos y top_k = 2 en un rango de parámetros manejable, incluyendo análisis de enrutamiento y especialización de expertos.
- Generación de texto por lotes en CPU o GPU modesta: el bajo número de parámetros activos reduce el coste por token, lo que permite procesar volúmenes moderados de texto en hardware limitado.
- Base para fine-tuning o destilación: al estar bajo Apache 2.0, puede servir como punto de partida para adaptaciones específicas de dominio en entornos bilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5 GiB con la cuantización Q4_K_M (4,99 GiB de pesos más overhead de contexto y caché KV).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para offload completo; la model card cita explícitamente tarjetas de 8 GB.
- Cabe en GPU de consumo: sí, con Q4_K_M y offload de las 28 capas (RTX 3060 Ti, RTX 4060, RTX 2070, etc.).
- Opciones de despliegue: llama.cpp (`llama-server` / `llama-cli`), Ollama, LM Studio y Jan.
- Configuración recomendada: `-ngl 99 -c 4096 --temp 0.6 --top-p 0.95`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de información suficiente sobre modelos comparables de la misma categoría (MoE bilingüe de ~8B con ~0,85B activos) en la información proporcionada. La comparación cuantitativa de rendimiento no está disponible.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| LongInn Li1 | 8,79B | ~0,85B | no disponible | Apache 2.0 | GGUF (Q4_K_M) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad o alucinación; se desconoce el comportamiento del modelo en dominios sensibles.
- El entrenamiento bilingüe 1:1 chino-inglés implica un soporte limitado o nulo para el español y otros idiomas.
- Solo se distribuye la cuantización Q4_K_M; no hay pesos en safetensors ni otras cuantizaciones publicadas en este repositorio, lo que limita el fine-tuning directo desde este repo.
- No se documenta la longitud máxima de contexto real; el valor de 4096 en el ejemplo de llama.cpp no debe interpretarse como el máximo del modelo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no existe validación comunitaria ni reportes de uso en producción.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debería asumirse su disponibilidad en pipelines que las requieran.
- La licencia Apache 2.0 permite uso comercial, pero al no haber información sobre la procedencia de los datos de entrenamiento no puede verificarse el cumplimiento de derechos de autor del corpus.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AgainsTurb/LongInn-Li1-MoE-GGUF
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
