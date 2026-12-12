# hfsteady/Huihui-Flash-Next-RadixArk-NVFP4-Basalt-RTX5090

## Resumen

Huihui-Flash-Next-RadixArk-NVFP4-Basalt-RTX5090 es un artefacto experimental de conversión y despliegue publicado por el usuario hfsteady. No se trata de un modelo entrenado desde cero, sino de una conversión a formato NVFP4 (FP4 de NVIDIA) de un checkpoint previo, edp1096/Huihui-RadixArk-Qwen3.8-Flash-Next-abliterated-NVFP4, empaquetada junto con un runtime compilado específico para GPU RTX 5090 (arquitectura sm120) sobre Linux x86_64 con CUDA 13.0. El autor declara explícitamente que no es un lanzamiento oficial de Huihui, Qwen, RadixArk ni Basalt.

El interés del artefacto es doble: por un lado documenta una ruta reproducible de cuantización FP4 con escalas UE4M3 y códigos E2M1 para los expertos enrutados de un modelo MoE, y por otro incluye un runner compilado con soporte de decodificación especulativa mediante cabezas MTP (multi-token prediction) derivadas del propio checkpoint. El repositorio ocupa 262,9 GB y se distribuye en siete partes ordenadas de 20 GiB.

La relevancia práctica es limitada y muy específica: sirve como referencia técnica para quienes investigan cuantización FP4 en hardware Blackwell y despliegue de MoE con decodificación especulativa, pero el propio autor advierte que la conversión correcta no implica paridad de calidad ni fiabilidad en benchmarks. El modelo base apunta a la familia Qwen3.8 con ventana de contexto cercana a 262K tokens, aunque los detalles de arquitectura y entrenamiento del checkpoint original no se detallan en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3.8 Flash-Next, según el nombre del checkpoint base); no se detalla en la información disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (aceptación verificada en pruebas de runtime, no benchmark) |
| Tipos de cuantización | NVFP4 para expertos enrutados (E2M1 con escalas UE4M3); Q8_0 para proyecciones densas BF16 y embeddings FP8 n-gram; Q2_0 para expertos MTP; Q8_0 para matrices densas MTP seleccionadas |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiqueta `license: other` en la model card) |
| Formato de pesos | pack propietario Basalt dividido en partes de 20 GiB; no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El checkpoint de origen es un modelo de mezcla de expertos de la familia Qwen3.8 Flash-Next, en una variante "abliterated" (sin rechazo aprendido) publicada por edp1096. Sobre ese checkpoint, esta conversión aplica una re-cuantización selectiva: los expertos enrutados principales conservan los códigos E2M1 y las escalas UE4M3 del origen, cambiando solo el empaquetado; las proyecciones densas BF16 pasan a Q8_0; los embeddings FP8 n-gram pasan a Q8_0 en orden numérico de shard. No hay recalentamiento de activaciones, ni proyector de visión, ni entrenamiento adicional.

La innovación técnica destacable es el tratamiento de las cabezas MTP: se extraen de los tensores BF16 del propio checkpoint en lugar de usar el drafter autodestilado del pack Basalt estándar. Los expertos MTP se cuantizan a Q2_0 y las matrices densas MTP seleccionadas a Q8_0, lo que permite decodificación especulativa con menor huella de memoria. El runtime compilado (commit 463d92e8 del repositorio jesdga95/basalt) está construido para sm120 con CUDA 13.0 y CPU con AVX2. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto en modalidad únicamente textual; no incluye proyector de visión.
- Razonamiento y aritmética sintética verificados en pruebas de runtime (no benchmarks formales).
- Soporte de tool calling y round trips de herramientas, validados en pruebas sintéticas.
- Atribución de roles en conversaciones multi-turno: una sonda posterior falló en la atribución de roles, por lo que la consistencia no está garantizada.
- Contexto largo: aceptación de entradas cercanas a 262K tokens verificada en el pod de pruebas.
- Decodificación especulativa mediante cabezas MTP propias del checkpoint.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en cuantización FP4: el pack sirve como referencia reproducible para estudiar el impacto de NVFP4 (E2M1 + UE4M3) en expertos enrutados de un MoE, comparando contra el checkpoint BF16/FP8 de origen.
- Despliegue en una única RTX 5090: el runtime compilado y las partes de 20 GiB permiten levantar inferencia en un pod con una sola GPU Blackwell, útil para laboratorios con hardware consumer de gama alta.
- Pruebas de decodificación especulativa: las cabezas MTP cuantizadas a Q2_0/Q8_0 permiten medir la relación entre precisión del drafter y tasa de aceptación en sm120.
- Validación de pipelines de restauración: los scripts de `restore/` y `reproduce/` documentan un flujo con verificación SHA256, rechazo de acceso no autenticado y ensamblado por partes, reutilizable como plantilla de despliegue seguro.
- Evaluación de contexto largo: la ventana cercana a 262K tokens permite experimentar con tareas de recuperación y resumen de documentos extensos, aunque el autor advierte que no hay benchmarks de retrieval.
- Auditoría de artefactos comunitarios: el repositorio incluye `ARTIFACTS.json`, `SHA256SUMS` y `artifact-lock.json`, lo que facilita reproducir y auditar una conversión no oficial antes de integrarla en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las comprobaciones realizadas son de runtime (checksums, inferencia autenticada, rechazo de acceso no autorizado, aritmética sintética, roles, tool round trips y aceptación de contexto cercano a 262K), no benchmarks amplios de calidad o recuperación, y que el texto generado en pruebas ha incluido errores factuales.

## Requisitos de hardware

- GPU: una NVIDIA RTX 5090 (sm120) como mínimo y configuración de referencia; el runtime está compilado para sm120 con CUDA 13.0.
- VRAM: no disponible de forma explícita; el pack completo pesa 262,9 GB en disco, por lo que el ensamblado requiere almacenamiento y el runtime aplica una carga por partes cuyo consumo exacto en VRAM no se detalla.
- CPU y RAM: AVX2 obligatorio; el pod de pruebas contó con 188 GB de RAM y 24 vCPU, y se recomienda un margen comparable.
- Almacenamiento: al menos 350 GiB de scratch para descarga, verificación y ensamblado.
- Sistema operativo: Linux x86_64; imagen base probada `runpod/pytorch:1.0.7-cu1300-torch291-ubuntu2404-cluster`, con CUDA 13.2 en el host (runtime construido con 13.0).
- Despliegue: runner Basalt propio con API ligada a `127.0.0.1:18360` y clave generada localmente; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos propietario impide usarlos directamente.
- Latencia y throughput: no disponibles; el autor menciona mediciones de velocidad pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Flash-Next-RadixArk-NVFP4-Basalt-RTX5090 | no disponible (MoE) | ~262K | Pack Basalt NVFP4 | qwen-community-license-1.0 | Hugging Face, 0 descargas |
| edp1096/Huihui-RadixArk-Qwen3.8-Flash-Next-abliterated-NVFP4 (base) | no disponible | no disponible | NVFP4 | no disponible | Hugging Face |
| Pack Basalt estándar (drafter autodestilado) | no disponible | no disponible | Basalt | no disponible | Repositorio Basalt |

No se dispone de datos de rendimiento comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto no oficial: el autor declara que no es un lanzamiento de Huihui, Qwen, RadixArk ni Basalt, y que la conversión correcta no implica calidad ni paridad de benchmarks.
- Errores factuales documentados: el texto generado en pruebas ha incluido fallos factuales; no debe inferirse fiabilidad legal o financiera del éxito de serving.
- Inconsistencia en atribución de roles: una sonda posterior falló en la atribución de roles aunque la aritmética y el tool round trip pasaron.
- Modelo "abliterated": la variante de origen elimina el rechazo aprendido, lo que aumenta el riesgo de contenido inapropiado y requiere filtros externos en producción.
- Licencia: qwen-community-license-1.0 con implicaciones para uso comercial que deben revisarse en el archivo LICENSE-model.txt; el autor etiqueta la licencia como "other".
- Restricciones de despliegue: API solo en localhost con clave local; no se debe exponer el puerto sin autenticación ni publicar la clave; el runtime no es reubicable y debe extraerse bajo `/workspace`.
- Dependencia de red: la restauración requiere acceso a PyPI, al registro de la imagen base y a Hugging Face; no es un bundle air-gapped.
- Formato propietario: no compatible con ecosistemas estándar (GGUF, safetensors, vLLM), lo que limita la portabilidad.
- Idiomas y sesgos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hfsteady/Huihui-Flash-Next-RadixArk-NVFP4-Basalt-RTX5090
- Checkpoint base: https://huggingface.co/edp1096/Huihui-RadixArk-Qwen3.8-Flash-Next-abliterated-NVFP4
- Motor Basalt: https://github.com/jesdga95/basalt
- Licencia del modelo: https://huggingface.co/hfsteady/Huihui-Flash-Next-RadixArk-NVFP4-Basalt-RTX5090/blob/main/LICENSE-model.txt
