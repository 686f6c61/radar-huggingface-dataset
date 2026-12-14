# 9bow/webtorch-models

## Resumen

WebTorch browser bundles es un repositorio de artefactos de ejecución exportados por el proyecto WebTorch, desarrollado por el usuario 9bow. No se trata de un modelo entrenado desde cero ni de un checkpoint estándar de Transformers, sino de un conjunto de bundles estáticos verificados por hash que permiten ejecutar modelos de texto directamente en el navegador mediante WebGPU. Cada directorio agrupa el manifiesto, los grafos computacionales, los kernels WGSL, los ficheros del tokenizador y los fragmentos de pesos necesarios para que el runtime cargue todos los recursos de forma relativa a `manifest.json`.

El repositorio incluye bundles derivados de modelos Qwen (identificados por nombres como `qwen35-08b-fp32-8k-token-major-home`) y de modelos EXAONE, cada uno sujeto a la licencia de su modelo de origen. El tamaño total del repositorio es de 57 GB, lo que refleja la presencia de múltiples perfiles de precisión y variantes de contexto. La relevancia actual reside en que demuestra la viabilidad de inferencia de modelos de lenguaje en el cliente sin servidor, con verificación de integridad de los artefactos y soporte de perfiles cuantizados como diagnóstico opcional.

El autor advierte explícitamente de que los bundles son experimentales y que su existencia no certifica la calidad del modelo, su seguridad, su preparación para producción ni la compatibilidad con hardware amplio. La información pública disponible sobre arquitectura, datos de entrenamiento y benchmarks es muy limitada, por lo que esta ficha distingue en todo momento entre lo declarado y lo no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (bundles derivados de modelos Qwen y EXAONE; la arquitectura concreta no se detalla en la informacion disponible) |
| Parametros totales | no disponible (el nombre de bundle `qwen35-08b` sugiere ~8B, pero no se confirma como especificacion oficial) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre de bundle incluye `8k`, no confirmado como especificacion oficial) |
| Tipos de cuantizacion | perfiles cuantizados opcionales como diagnostico; el bundle de ejemplo usa `fp32`; no se enumeran los esquemas concretos |
| Idiomas soportados | no disponible |
| Licencia | other (cada bundle hereda la licencia de su modelo de origen: Qwen Model License para derivados Qwen; EXAONE Model License Agreement, con restricciones no comerciales, para derivados EXAONE) |
| Formato de pesos | bundles WebTorch propietarios del runtime (manifest, grafos, kernels WGSL, tokenizador y shards de pesos); no es un `model.safetensors` estandar |

## Arquitectura y entrenamiento

El repositorio no contiene modelos entrenados por el autor, sino artefactos de exportación de modelos preexistentes (Qwen y EXAONE) adaptados al runtime WebTorch. La arquitectura subyacente corresponde, por tanto, a la de los modelos de origen, que no se describe en la información disponible. Lo específico de estos bundles es el formato de empaquetado: un `manifest.json` que referencia grafos, kernels WGSL para WebGPU, ficheros de tokenizador y shards de pesos, todo verificado por hash para garantizar la integridad de la carga en el navegador.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni sobre etapas de RLHF, DPO o ajuste fino, ya que esa información pertenece a los modelos de origen y no se reproduce en la model card. La innovación técnica destacable es el propio runtime WebTorch: ejecución de inferencia de texto en el navegador sobre WebGPU, con descarga de recursos relativa al manifiesto y perfiles de cuantización tratados como diagnósticos opcionales salvo que el estado del directorio indique lo contrario.

## Capacidades

- Generación de texto en el navegador mediante WebGPU, a través del playground WebTorch.
- Carga de recursos verificados por hash desde un manifiesto público, lo que permite reproducibilidad en adaptadores WebGPU probados.
- Soporte de perfiles de precisión variable (el bundle de ejemplo es `fp32`) y de perfiles cuantizados opcionales como diagnóstico.
- Ejecución completamente en el cliente, sin necesidad de servidor de inferencia.
- Capacidades específicas de razonamiento, código, matemáticas, tool calling, agentes o multimodalidad: no disponibles en la información proporcionada; dependen del modelo de origen y no se documentan en la model card.
- Soporte multilingüe: no disponible.

## Casos de uso

- Demostraciones interactivas en navegador: cargar un bundle desde el manifiesto público y ejecutar generación de texto en el cliente permite publicar demos sin backend de inferencia, útil para prototipos y validación de experiencia de usuario.
- Evaluación de viabilidad de WebGPU: usar los bundles como banco de pruebas para medir si un adaptador WebGPU concreto soporta los kernels WGSL y los shards de pesos de un modelo de ~8B en fp32.
- Investigación sobre inferencia en el cliente: estudiar latencia, consumo de memoria y comportamiento de la cuantización en un entorno de navegador, comparando perfiles fp32 y cuantizados.
- Educación y divulgación: mostrar de forma tangible cómo se ejecuta un transformer en el navegador, con artefactos inspeccionables (manifiesto, grafos, kernels).
- Pruebas de reproducibilidad de artefactos: verificar la integridad por hash de los bundles y validar el proceso de exportación del runtime WebTorch en distintos adaptadores.
- Escenarios de privacidad por diseño: procesar texto sin enviar datos a un servidor, siempre que el caso de uso tolere las limitaciones experimentales y la licencia del modelo de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los bundles no certifican la calidad del modelo ni la preparación para producción, y no incluye métricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio completo ocupa 57 GB y el bundle de ejemplo es `fp32` con etiqueta `8k`, lo que sugiere requisitos de memoria elevados para ejecución en cliente.
- GPU recomendadas: no disponibles; la model card solo menciona "adaptadores WebGPU probados" sin enumerarlos.
- Compatibilidad con GPU de consumo: no confirmada; depende del adaptador WebGPU y del perfil de precisión.
- Opciones de despliegue: runtime WebTorch en navegador (playground en `https://9bow.github.io/webtorch/`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y un `model.safetensors` en crudo no puede sustituir al bundle exportado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (bundles de inferencia en navegador sobre WebGPU) con parámetros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- Los bundles son experimentales y no certifican calidad, seguridad, preparación para producción ni compatibilidad amplia de hardware.
- La licencia es "other": cada bundle hereda la licencia del modelo de origen. Los derivados de EXAONE están sujetos al EXAONE Model License Agreement, que incluye restricciones no comerciales cuando aplique; verificar antes de cualquier uso comercial.
- No se puede cargar un `model.safetensors` en crudo: es obligatorio usar el bundle exportado con su manifiesto.
- Los perfiles cuantizados son diagnósticos opcionales salvo que el estado del directorio indique lo contrario.
- Idiomas soportados, sesgos, riesgo de alucinación y limitaciones de contexto no están documentados en la información disponible.
- La reproducibilidad solo se ha demostrado en adaptadores WebGPU probados; el comportamiento en otros adaptadores no está garantizado.
- El repositorio tiene 0 descargas y 1 like, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/9bow/webtorch-models
- Playground WebTorch: https://9bow.github.io/webtorch/
- Repositorio del runtime WebTorch: https://github.com/9bow/webtorch
- Manifiesto de ejemplo: https://huggingface.co/9bow/webtorch-models/resolve/main/qwen35-08b-fp32-8k-token-major-home/manifest.json
