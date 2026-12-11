# jucee/Hy4-flash-DFly2

## Resumen

Hy4-flash-DFly2 es un drafter de decodificación especulativa en formato GGUF (Q8_0) extraído del modelo base tencent/Hy4-flash y empaquetado por el usuario jucee para su uso dentro de Jucee, una aplicación de escritorio libre y de código abierto para macOS que permite ejecutar modelos grandes en uno o varios Macs con Apple Silicon. No se trata de un modelo generativo autónomo, sino de un componente auxiliar de 845.683.361 parámetros (0,84 GiB en Q8_0) que propone tokens candidatos que el modelo objetivo verifica, de modo que la decodificación resultante es sin pérdida respecto a la del modelo base.

El interés del artefacto es fundamentalmente práctico: simplifica el despliegue de decodificación especulativa en hardware Apple Silicon (Metal) al distribuir un GGUF ya convertido, con SHA-256 fijado y descarga gestionada por la propia aplicación, sin necesidad de Python, Homebrew ni la CLI de Hugging Face. El repositorio incluye además el shard original de safetensors del que proceden los pesos del drafter, lo que permite auditar y reconstruir el GGUF.

La relevancia es acotada: el modelo solo tiene sentido como acelerador de tencent/Hy4-flash dentro del ecosistema Jucee, y su licencia hereda la Tencent Hy License 1.0 del modelo base. Para cualquier otro uso, el artefacto de referencia es el modelo base o sus cuantizaciones completas, no este drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa (DFly2) sobre el modelo base tencent/Hy4-flash; arquitectura interna del transformer no detallada en la informacion disponible |
| Parametros totales | 845.683.361 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado: `Hy4-flash-DFly2-Q8_0.gguf`, 898.757.760 bytes) |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (`tencent-hy-license`) |
| Formato de pesos | GGUF (Q8_0) y safetensors (shard original `model-00148-of-00148.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un drafter de decodificación especulativa denominado DFly2, cuyos pesos residen en el último shard del repositorio tencent/Hy4-flash (`model-00148-of-00148.safetensors`, 1.691.383.434 bytes, copia idéntica verificada por SHA-256). La conversión a GGUF se realiza con `ds4/gguf-tools/dfly2_convert.py` a partir de `config.json` y de ese shard, mediante el script `recipes/hy4-dfly2/hy4-dfly2.sh` del repositorio de Jucee. La información disponible no detalla la arquitectura interna del drafter (número de capas, dimensiones, mecanismo de atención) ni su procedimiento de entrenamiento.

El rasgo técnico definitorio es que la decodificación especulativa DFly2 es sin pérdida: el modelo objetivo verifica cada token propuesto por el drafter, de modo que la distribución de salida no se degrada. El autor advierte además que, en ejecuciones que transmiten los expertos de HY4-Flash desde SSD, no se emplea drafter; es decir, la aceleración solo aplica en el régimen de ejecución previsto por la aplicación. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre tencent/Hy4-flash, verificados por el modelo objetivo (resultado sin pérdida).
- Integración automática en Jucee: al descargar HY4-Flash desde el gestor de modelos, la aplicación obtiene y activa este drafter (destino de descarga `hy4-dfly2`).
- Ejecución en Apple Silicon mediante Metal, con macOS 15 o posterior como requisito.
- Verificación de integridad de la descarga por tamaño fijado y SHA-256, con reanudación de descargas interrumpidas.
- Reconstrucción reproducible del GGUF a partir del shard y la configuración del modelo base.
- No es un modelo de propósito general: no se documentan capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo propias.

## Casos de uso

- Aceleración de inferencia local en Mac: el drafter propone tokens que HY4-Flash verifica, reduciendo el número de pasos de decodificación del modelo objetivo en equipos Apple Silicon con Metal.
- Despliegue sin fricción en estaciones de trabajo macOS: al venir como GGUF Q8_0 preconvertido, evita instalar Python, Homebrew o la CLI de Hugging Face en el equipo del desarrollador.
- Reproducibilidad y auditoría de artefactos: el SHA-256 publicado y la copia idéntica del shard de origen permiten verificar que el GGUF corresponde a los pesos oficiales de tencent/Hy4-flash.
- Reconstrucción en pipelines internos: el script `recipes/hy4-dfly2/hy4-dfly2.sh` permite regenerar el drafter desde el modelo base en un clon del código de Jucee, útil para integrarlo en procesos de build propios.
- Evaluación de decodificación especulativa: sirve como caso de estudio para medir el impacto de un drafter de 0,84 GiB sobre un modelo objetivo mayor en hardware de consumo.
- Distribución en entornos con ancho de banda limitado: el tamaño reducido del archivo (0,84 GiB) frente al modelo completo facilita su inclusión en imágenes o instaladores internos.
- Inferencia distribuida entre varios Macs: Jucee soporta ejecutar modelos grandes repartidos entre varios equipos, escenario en el que el drafter se descarga y activa de forma gestionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de aceptación del drafter, aceleración medida (tokens por segundo), latencia ni comparaciones con otras técnicas de decodificación especulativa.

## Requisitos de hardware

- VRAM o memoria unificada: el drafter ocupa 0,84 GiB en Q8_0; el consumo total vendrá dominado por el modelo objetivo HY4-Flash.
- Hardware soportado: Apple Silicon con macOS 15 o posterior, con backend Metal.
- GPU de consumo: el drafter cabe holgadamente en cualquier Mac con Apple Silicon; no se documenta soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: aplicación Jucee (instalación mediante `curl -fsSL https://jucee.ai/install.sh | sh` o DMG desde GitHub Releases); descarga por línea de comandos con `./download_model.sh hy4-dfly2 --dir ~/Models` desde un clon del código fuente. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que las ejecuciones que transmiten expertos desde SSD no usan drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-DFly2 (este) | 845.683.361 | no disponible | Drafter especulativo para HY4-Flash | Tencent Hy License 1.0 | GGUF Q8_0 en Hugging Face, integrado en Jucee |
| tencent/Hy4-flash | no disponible en la informacion proporcionada | no disponible | Modelo generativo objetivo | Tencent Hy License 1.0 | Pesos safetensors en Hugging Face |
| jucee/Hy4-flash-GGUF | no disponible en la informacion proporcionada | no disponible | Cuantizacion GGUF del modelo base para Jucee | Tencent Hy License 1.0 | GGUF en Hugging Face |

No se dispone de información sobre otros drafters de decodificación especulativa comparables (por ejemplo, variantes EAGLE o Medusa) asociados a este modelo base, por lo que la comparativa se limita a los artefactos del mismo ecosistema.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo objetivo tencent/Hy4-flash no produce salidas útiles; su función es exclusivamente proponer tokens candidatos.
- Dependencia de plataforma: diseñado para Jucee sobre Apple Silicon y Metal con macOS 15 o posterior; no se documenta soporte para otros backends.
- Sin datos de rendimiento: no hay métricas publicadas de tasa de aceptación ni de aceleración real, por lo que la ganancia en producción debe medirse localmente.
- Cobertura lingüística desconocida: la información disponible no especifica idiomas soportados.
- Riesgo de alucinación: no evaluable de forma independiente, ya que la verificación recae en el modelo objetivo; la calidad final hereda la de HY4-Flash.
- Restricciones de licencia: los pesos del drafter y del modelo base se rigen por la Tencent Hy License 1.0, no por una licencia permisiva; debe revisarse el archivo `LICENSE` antes de cualquier uso comercial. Jucee, la aplicación, es Apache 2.0, pero ello no se extiende a los pesos.
- Sesgos: no documentados en la información disponible; serán los del modelo base.
- Trazabilidad: el repositorio tiene 192 descargas y ningún "like", y su fecha de creación es posterior a la del modelo base, por lo que conviene verificar el SHA-256 publicado antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jucee/Hy4-flash-DFly2
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Cuantización GGUF del modelo base para Jucee: https://huggingface.co/jucee/Hy4-flash-GGUF
- Sitio de Jucee: https://jucee.ai
- Instalador: https://jucee.ai/install.sh
- Releases de Jucee: https://github.com/bitnautlabs/jucee/releases/latest
- Código fuente de Jucee: https://github.com/bitnautlabs/jucee
- Script de reconstrucción del drafter: https://github.com/bitnautlabs/jucee/blob/main/recipes/hy4-dfly2/hy4-dfly2.sh
