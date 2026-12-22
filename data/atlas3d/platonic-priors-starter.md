# Atlas3D/platonic-priors-starter

## Resumen

Atlas3D/platonic-priors-starter es un paquete de datos y pesos dispersos publicado por Atlas3D bajo licencia Apache-2.0, etiquetado como "Stage 2 (Exp 12 Alpha `t == 0`)". No es un modelo de lenguaje en el sentido habitual: se presenta como un "starter pack" de tarjetas `.bullion` con priors dispersos de 32 dimensiones, mapas de proyeccion plana y un pack de prosodia sin datos personales, orientado a un flujo de trabajo con ComfyUI (carpeta destino `platonic_priors`).

El contenido procede de 27 autores de dominio publico de Project Gutenberg anteriores a 1925, con variantes de radio `r=1,2,4,16,24` y veredictos de ida y vuelta de `flat_projection_gate` embebidos. El paquete incluye un manifiesto sellado con SHA-256 y una garantia de "zero-pickle": todos los binarios usan `.safetensors`, `.kkvz` o `.bullion` con `allow_pickle=False`.

Su relevancia actual es limitada y experimental: se trata de un artefacto de investigacion en fase alpha (`certifies_zero_unknowns: false`), con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados. No sustituye a un modelo generativo; funciona como material auxiliar de priors y estilo para pipelines de Atlas3D/ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de priors dispersos y tarjetas `.bullion`, no un modelo transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors`, `.kkvz`, `.bullion` (garantia zero-pickle, `allow_pickle=False`) |

## Arquitectura y entrenamiento

No se describe una arquitectura de red neuronal en la informacion disponible. El artefacto se compone de ficheros JSON y binarios `.bullion` con coordenadas de priors dispersos de 32 dimensiones (`global27_sparse_prior_coords_32d.json`), resultados de la fase experimental (`exp12_s2_bullion_lt3_results.json`) y tarjetas `.bullion` por radio (`gutenberg27_r1`, `r2`, `r4`, `r16`, `r24`) mas un pack de estilo de prosodia (`prosody_style_starter.bullion`).

Los datos de origen son textos de dominio publico de Project Gutenberg de 27 autores anteriores a 1925. No se informa del numero de tokens, composicion del dataset ni de si hubo tecnicas de ajuste como RLHF o DPO. La innovacion tecnica declarada es el sellado SHA-256 del manifiesto, los veredictos de ida y vuelta de `flat_projection_gate` embebidos en las tarjetas y la garantia de ausencia de pickle en todos los binarios.

## Capacidades

- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues; el campo de idiomas figura como no disponible.
- Capacidad especifica del artefacto: suministrar priors dispersos de 32 dimensiones, mapas de proyeccion plana y un pack de prosodia de estilo sin PII para su uso en ComfyUI (carpeta `platonic_priors`).
- Integridad verificable mediante manifiesto con hashes SHA-256 y carga segura sin pickle.

## Casos de uso

- Integracion en ComfyUI como carpeta de recursos `platonic_priors`: el paquete se copia en la carpeta clave indicada para alimentar nodos de Atlas3D con priors dispersos y tarjetas `.bullion`.
- Verificacion de integridad en pipelines de datos: el manifiesto SHA-256 permite comprobar que los ocho ficheros no han sido alterados antes de cargarlos.
- Carga segura en entornos de produccion: la garantia `allow_pickle=False` sobre `.safetensors`, `.kkvz` y `.bullion` reduce el riesgo de ejecucion de codigo arbitrario al deserializar pesos.
- Experimentacion con proyeccion plana: los veredictos de ida y vuelta de `flat_projection_gate` permiten evaluar la consistencia de la proyeccion sobre las tarjetas por radio.
- Analisis de estilo prosodico: `prosody_style_starter.bullion` sirve como referencia de estilo sin datos personales para tareas de prosodia.
- Reproduccion de experimentos en fase alpha: los resultados de `exp12_s2_bullion_lt3_results.json` permiten replicar la fase Stage 2 con `t == 0`, asumiendo que `certifies_zero_unknowns` es falso.
- Estudio de corpus historico: las tarjetas derivadas de 27 autores de Gutenberg anteriores a 1925 pueden usarse como base para analisis de dominio publico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no es un modelo de inferencia generativa).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica; el paquete son ficheros de datos de entre 1.042 y 25.274 bytes, sin requisitos de aceleracion por GPU declarados.
- Opciones de despliegue: carga en ComfyUI (carpeta `platonic_priors`) y lectura de JSON/`.bullion`/`.safetensors` con `allow_pickle=False`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (paquetes de priors y tarjetas `.bullion` para ComfyUI).

## Limitaciones y advertencias

- Fase alpha experimental: Stage 2, Exp 12 Alpha con `t == 0` y `certifies_zero_unknowns: false`; no hay garantia de que el paquete este libre de incognitas.
- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento; no debe evaluarse como tal.
- Sin metricas de rendimiento ni benchmarks publicados.
- Sin idiomas declarados ni pipeline definido en Hugging Face.
- Sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.
- El corpus de origen es de dominio publico anterior a 1925; su uso debe respetar esa condicion y la licencia Apache-2.0 del paquete.
- La licencia Apache-2.0 permite uso comercial del artefacto, pero no se acredita idoneidad para produccion.
- Dependencia de ComfyUI y de la carpeta clave `platonic_priors` para su uso previsto.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/platonic-priors-starter
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
