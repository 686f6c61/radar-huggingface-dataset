# dlaszlo/NemoChonk-Nano-95B-A7B-Preview-Strata

## Resumen

NemoChonk Nano 95B A7B Preview Strata es una conversión comunitaria del modelo Mistral 5 Nano Preview de Mistral AI, preparada por el usuario dlaszlo para el motor de inferencia Strata (un fork de llama.cpp). El repositorio incluye un GGUF de pesos de lenguaje en formato BF16/MXFP4 junto con pesos de imagen separados en `vision.safetensors` (276 tensores BF16) para el codificador de imágenes en CPU del fork. El modelo fue convertido sin entrenamiento adicional.

Con 95.192.439.439 parámetros totales y una arquitectura de mezcla de expertos con aproximadamente 7B de parámetros activos (indicado por el sufijo A7B), el modelo mantiene la capacidad de razonamiento de una arquitectura de ~95B con un coste de inferencia propio de un modelo pequeño. La ventana de contexto configurada en Strata es de 262.144 tokens. El repositorio ocupa 61,4 GB e incluye el tokenizador Tekken de Mistral, el vocabulario preparado y la plantilla de chat.

Es relevante para desarrolladores que quieran desplegar localmente un modelo multimodal de Mistral con contexto muy largo en el motor Strata, aunque requiere un entorno específico y no funciona con cargadores GGUF genéricos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el sufijo A7B y la mención a "routed experts"; detalles completos no disponibles |
| Parámetros totales | 95.192.439.439 |
| Parámetros activos | Aproximadamente 7B (inferido del sufijo A7B; no confirmado oficialmente) |
| Longitud de contexto | 262.144 tokens (configuración recomendada `--ctx 262144`; el contexto real depende de la memoria asignada al motor) |
| Tipos de cuantización | BF16/MXFP4 para el lenguaje; BF16 para los pesos de imagen |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | GGUF (`NemoChonk-Nano-95B-A7B-Preview-BF16-MXFP4.gguf`, 1.048 tensores) + `vision.safetensors` (276 tensores BF16) + `tekken.json` + directorio `tokenizer/` |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview de Mistral AI, con 95.192.439.439 parámetros totales y una arquitectura de mezcla de expertos. La conversión a GGUF utilizó el convertidor de llama.cpp b13456 con las opciones `--mistral-format --outtype bf16 --no-mtp`. Los expertos enrutados emplean cuantización MXFP4, mientras que el resto de pesos mantiene BF16. El módulo opcional de predicción multitoken (MTP) fue eliminado durante la conversión.

Los pesos de imagen se extrajeron del mismo checkpoint original de cuatro shards mediante la herramienta `nano_vision.py extract` de Strata, generando 276 tensores BF16 destinados a un codificador de imágenes en CPU. El convertidor Tekken de Strata produjo los archivos de tokenizador en tiempo de ejecución (vocabulario, merges, tipos de token y plantilla de chat). No se realizó entrenamiento adicional durante la conversión, por lo que el modelo hereda las características de entrenamiento del modelo base, que no están detalladas en la información disponible.

## Capacidades

- Generación de texto conversacional en el formato de chat compatible con la plantilla de Mistral.
- Procesamiento de imágenes mediante el codificador de visión en CPU de Strata (`vision.safetensors`), aunque requiere el entorno Python de Nano y no es compatible con cargadores GGUF genéricos de proyectores.
- Contexto muy largo de hasta 262.144 tokens configurado en el motor Strata, útil para documentos extensos y conversaciones multi-turno.
- Inferencia con mezcla de expertos que reduce el coste computacional a ~7B parámetros activos.
- Compatibilidad con el motor nativo `strata-nemochonk` de Strata.
- Uso de tokenizador Tekken de Mistral.
- Soporte multilingüe: no disponible (no confirmado en la información).

## Casos de uso

- **Análisis de documentos extensos**: el contexto de 262.144 tokens permite cargar manuales, contratos o informes completos en una sola pasada, con razonamiento sobre el conjunto sin fragmentación.
- **Asistentes conversacionales de larga duración**: sus ~7B parámetros activos mantienen un coste de inferencia manejable en conversaciones multi-turno prolongadas, donde un modelo denso de 95B sería prohibitivamente caro.
- **Automatización de visión por documento**: gracias a `vision.safetensors` y al codificador de imágenes en CPU, puede procesar capturas, formularios o ilustraciones en pipelines de digitalización en el servidor local.
- **Procesamiento de código con contexto largo**: si el modelo base hereda las capacidades de código de Mistral, permite analizar repositorios enteros usando la ventana amplia; conviene validar en producción.
- **Despliegue local en estaciones de trabajo**: la cuantización MXFP4 de los expertos enrutados facilita ejecutar un modelo de 95B en hardware con VRAM moderada dentro del motor Strata.
- **Investigación sobre cuantización y MoE**: el repositorio sirve de referencia reproducible para el flujo llama.cpp → Strata con expertos MXFP4 y codificador de visión separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño total del repositorio: 61,4 GB, de los cuales la mayor parte corresponde al GGUF de lenguaje BF16/MXFP4 y a `vision.safetensors`.
- VRAM estimada: no disponible con precisión; el modelo requiere colocar los expertos enrutados según la memoria asignada al motor Strata ("expert placement"). Una carga completa en BF16/MXFP4 se aproxima a la decena de decenas de GB, pero no se ha confirmado.
- GPU recomendadas: no disponible en la información. La naturaleza MoE (~7B activos) sugiere GPUs de gama alta con VRAM amplia (A100/H100), pero no hay confirmación oficial.
- ¿Cabe en GPU de consumo? No confirmado. El tamaño del GGUF podría hacerlo viable en configuraciones de 24–48 GB solo con colocación parcial de expertos, pero no se dispone de datos.
- Motores de despliegue: nativo `strata-nemochonk` dentro del fork Strata. No es compatible con cargadores GGUF genéricos para el codificador de visión.
- Parámetros de ejecución requeridos: `--ctx 262144` y `--mtp 0`, con archivos de calibración y colocación de expertos específicos por máquina.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Motor de despliegue |
|---|---|---|---|---|
| NemoChonk Nano 95B A7B Preview Strata (este repo) | 95.192.439.439 (~7B activos) | 262.144 tokens (configurado en Strata) | Mistral 5 Ecosystem Open-Weight License | Strata (`strata-nemochonk`) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95.192.439.439 | No disponible | Mistral 5 Ecosystem Open-Weight License | Según Mistral/llama.cpp compatibles |
| Alternativas de la misma categoría (otras MoE ~100B activos ~7B de la familia Mistral) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con alternativas concretas.

## Limitaciones y advertencias

- El modelo es una conversión comunitaria sin entrenamiento adicional; su rendimiento sigue los del modelo base, que no están documentados en la información disponible.
- La ventana de 262.144 tokens es una configuración, no una garantía: el contexto efectivo depende de la memoria asignada al motor Strata y de la colocación de expertos.
- El codificador de visión en CPU requiere el entorno Python de Nano y no funciona con cargadores GGUF genéricos de proyectores; esto limita la portabilidad a otros motores.
- Licencia: Mistral 5 Ecosystem Open-Weight License. El uso comercial como Modelo como Servicio (MaaS) o para licenciatarios que superen cierto umbral de ingresos agregados requiere licencia comercial separada (Sección 2). Deben conservarse avisos de atribución en copias.
- Los archivos de calibración y colocación de expertos son específicos de cada máquina, lo que complica la portabilidad entre entornos.
- El módulo MTP fue eliminado, por lo que no hay decodificación especulativa multitoken.
- No se dispone de información sobre idiomas, sesgos, tasas de alucinación o restricciones de contexto efectivo del modelo base.
- El repositorio no cuenta con descargas ni likes registrados, lo que indica ausencia de validación comunitaria a fecha de publicación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dlaszlo/NemoChonk-Nano-95B-A7B-Preview-Strata
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint original (four-shard): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/734979ee6f2e51b194a223139ce58b00f7a6dde2
- Fork Strata: https://github.com/dlaszlo/strata
- Configuración del servidor Nano de Strata: https://dlaszlo.github.io/localllm/setup/server/nano/
- Entorno Python de Nano: https://dlaszlo.github.io/localllm/setup/nano/
- Convertidor de llama.cpp b13456: https://github.com/ggml-org/llama.cpp/tree/b13456
- Plantilla de chat de Strata: https://github.com/dlaszlo/strata/blob/main/terminal/data/nemochonk-chat_template.jinja
- Licencia Mistral 5 Ecosystem Open-Weight: LICENSE.md (incluida en el repositorio)
- Licencia de Strata (MIT): LICENSE-Strata (incluida en el repositorio)
