# Monero/gguf2strata

## Resumen

`gguf2strata` no es un modelo de lenguaje, sino una herramienta CLI publicada en Hugging Face bajo el identificador `Monero/gguf2strata`. Su función es convertir modelos en formato GGUF (junto con LoRAs en GGUF) en perfiles listos para servirse con Strata, el motor de inferencia con el que trabaja, automatizando la inspección, la fusión de adaptadores, la división de troncos y el empaquetado de ficheros auxiliares. El repositorio tiene 0 descargas y 0 likes, y la model card remite a un repositorio de GitHub externo (`YellowRoseCx/gguf2strata`).

La herramienta aborda un problema operativo concreto: preparar modelos GGUF para Strata requiere editar ficheros JSON a mano, dividir troncos y gestionar carpetas de empaquetado. `gguf2strata` automatiza esos pasos con un único comando, incluyendo la fusión de LoRAs sobre pesos cuantizados sin recuantización de los tensores no afectados. Soporta familias como Qwen4-35B-A3B, Qwen3.8-Flash-Next, Qwen3.6-35B-A3B y Ling-3.2-Air, según los "shapes" compilados de Strata.

Es relevante para desarrolladores que despliegan modelos GGUF con Strata y necesitan aplicar adaptadores LoRA, cambiar entre modelos por alias y ajustar parámetros de servicio (puerto, contexto, KV, MTP, visión) sin tocar configuración manual. No se trata, por tanto, de un modelo con parámetros, contexto o capacidades de generación propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (herramienta CLI, no modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (configurable vía `--ctx`, p. ej. 131072) |
| Tipos de cuantizacion | soporta GGUF cuantizados (Q8_0, i-quants como IQ3_XXS con fallback a Q8_0); empaquetado MTP en BF16/F16/Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (entrada y salida); perfiles Strata |

## Arquitectura y entrenamiento

No aplica: `gguf2strata` es una utilidad de línea de comandos, no un modelo entrenado. Su diseño se apoya en el motor Strata, que usa "engines" compilados por arquitectura ("shapes"). La herramienta incluye un lanzador que reutiliza el Python 3.12 empaquetado con Strata (con `numpy` y `gguf` disponibles), por lo que no requiere virtualenv.

Las operaciones principales que implementa son: inspección de GGUF y LoRA (arquitectura, shards, ubicación de la tabla PLE, necesidad de split de tronco Qwen4, rango/alpha/capas objetivo del LoRA); fusión de LoRA sobre GGUF cuantizados, incluyendo proyecciones lineales 2D, expertos enrutados MoE 3D (`ffn_down_exps`, `ffn_gate_exps`, `ffn_up_exps`) en trozos de baja RAM, tablas de embeddings con la orientación exacta de `ggml_get_rows`, apilado de múltiples LoRAs con escalas por adaptador y copia byte a byte de tensores no tocados y metadatos KV; preparación automática de ficheros requeridos por Strata (split de tronco Qwen4 de 40 capas, carpeta de pack con `iq_pack.py --compat-bf16`, `expert-profile` uniforme y empaquetado MTP); y servicio diario con `list`/`serve` y flags como `--port`, `--no-vision`, `--no-mtp`, `--spec`, `--kv`, `--ctx`, `--loop` y `--plan`.

## Capacidades

- Inspección de cualquier GGUF o LoRA en menos de un segundo (`gguf2strata inspect`).
- Fusión de LoRAs GGUF sobre GGUFs cuantizados (`merge-lora`, `apply-lora`, `import --lora`).
- Soporte de proyecciones lineales 2D y expertos MoE 3D en streaming de baja RAM.
- Fusión sobre tablas de embeddings respetando la orientación de GGML.
- Apilado de múltiples LoRAs con escalas por adaptador (`--lora a.gguf:1.0 --lora b.gguf:0.5`).
- Preservación byte a byte de tensores no afectados y de metadatos KV (tokenizer, chat template).
- Fallback de tipo (`--fallback-dtype Q8_0`) para i-quants exóticos no reencodificables en Python.
- Preparación automática de perfiles Strata: split de tronco Qwen4, pack folder, `expert-profile` y empaquetado MTP.
- Gestión de servicio por alias con `list` y `serve`, con flags de puerto, visión, MTP, especulación, KV y contexto.
- Modo `--plan` para dry-run del comando exacto del motor.
- Compatibilidad declarada con Qwen4-35B-A3B (`qwen4exp`), Qwen3.8-Flash-Next (`qwen35moe`/`qwen3next`), Qwen3.6-35B-A3B (`qwen3moe`) y Ling-3.2-Air (`bailingmoe2`).

## Casos de uso

- Despliegue de modelos GGUF en Strata: importar un GGUF multi-shard o de fichero único con `gguf2strata import`, indicando nombre, directorio de salida, MTP, mmproj, puerto, tipo de KV y contexto, para obtener un perfil listo para servir sin editar JSON.
- Aplicación de adaptadores LoRA en producción: fusionar un LoRA sobre un modelo base cuantizado con `apply-lora` conservando intactos los tensores no afectados y los metadatos KV, lo que evita recuantizaciones y pérdidas asociadas.
- Apilado de adaptadores con escalas: combinar varios LoRAs con pesos distintos (`--lora a.gguf:1.0 --lora b.gguf:0.5`) para ajustar el comportamiento del modelo sin reentrenar.
- Cambio rápido entre modelos en un servidor: usar `gguf2strata list` y `gguf2strata serve <alias>` para alternar modelos por nombre corto y ajustar puerto, visión, MTP, especulación, KV o contexto al vuelo.
- Integración en pipelines de CI/CD: ejecutar `import` o `merge-lora` de forma no interactiva para generar artefactos de modelo versionados y reproducibles antes de desplegarlos.
- Depuración y validación previa al servicio: usar `--plan` para inspeccionar el comando exacto del motor y `inspect` para verificar arquitectura, shards y necesidad de split antes de servir.
- Preparación de modelos Qwen4 de 40 capas: automatizar el split de tronco con `qwen4_split_gguf.py` y la generación de la carpeta de pack con `iq_pack.py --compat-bf16`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No disponible para VRAM de inferencia: depende del modelo GGUF que se sirva, no de la herramienta.
- La fusión de LoRA sobre expertos MoE 3D se realiza en trozos de baja RAM, según la model card.
- No se especifican GPU recomendadas ni mínimos de VRAM para la herramienta.
- No se indica si cabe en GPU de consumo; depende del modelo subyacente.
- Despliegue mediante el motor Strata; la herramienta actúa como capa de preparación y servicio (`serve`).
- No se publican latencias ni throughput estimados.
- El lanzador usa el Python 3.12 empaquetado con Strata, sin virtualenv.

## Comparativa con modelos similares

No disponible. `gguf2strata` es una utilidad CLI específica para Strata y no un modelo de lenguaje; no se han identificado en la información proporcionada alternativas comparables de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni razonamiento; cualquier evaluación de capacidades debe hacerse sobre el modelo GGUF subyacente.
- El soporte está limitado a las familias con "shapes" compilados en Strata (Qwen4-35B-A3B, Qwen3.8-Flash-Next, Qwen3.6-35B-A3B, Ling-3.2-Air); otras arquitecturas pueden no funcionar.
- La fusión de LoRA sobre i-quants exóticos puede requerir `--fallback-dtype Q8_0`, lo que reencodifica los tensores tocados y puede introducir diferencias respecto al original.
- Depende del ecosistema Strata y de su Python empaquetado; no se documenta compatibilidad con otros motores.
- Repositorio con 0 descargas y 0 likes: madurez y soporte comunitario no verificables.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma propias, al no ser un modelo.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los modelos GGUF y LoRAs que se procesen.
- Los resultados de búsqueda web sobre "Monero" corresponden a la criptomoneda y no guardan relación con esta herramienta; no deben usarse como fuente.

## Enlaces

- Hugging Face: https://huggingface.co/Monero/gguf2strata
- Repositorio GitHub: https://github.com/YellowRoseCx/gguf2strata
