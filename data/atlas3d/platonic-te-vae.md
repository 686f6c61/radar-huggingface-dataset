# Atlas3D/platonic-te-vae

## Resumen

Atlas3D/platonic-te-vae es un repositorio de artefactos de compresión e investigación publicado por Atlas3D bajo licencia Apache-2.0, orientado a text encoders y VAE en el ecosistema ComfyUI. No es un modelo de lenguaje generativo al uso: su contenido consiste en un codebook hexagonal de 64 puntos sobre la retícula Weyl-A2, una receta de cuantización INT4 con granularidad de grupo 64 mediante AWQ equilibrado (`sqrt(act_rms/w_rms)`) y ficheros JSON con resultados de experimentos de condicionamiento y falsificación de una compuerta de proyección plana (`flat_projection_gate`).

El artefacto se enmarca en la etapa 2 del experimento Exp 12 Alpha con `t == 0`, y la propia model card declara `certifies_zero_unknowns: false`, lo que indica que el autor no certifica ausencia de incógnitas en el resultado. El repositorio ocupa 0,9 GB y no registra descargas ni "likes" en el momento de la consulta.

Su relevancia es acotada: se trata de material experimental de compresión de pesos y condicionamiento, no de un modelo listo para producción. Los ficheros de pesos se almacenan en formatos sin pickle (`.safetensors`, `.kkvz`, `.bullion`) con `allow_pickle=False`, y el destino en ComfyUI es la carpeta `text_encoders`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de compresión: codebook Weyl-A2 de 64 puntos y receta de cuantización AWQ INT4-g64) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 con grupo de 64 y receta AWQ equilibrada `sqrt(act_rms/w_rms)` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors`, `.kkvz`, `.bullion` (sin pickle, `allow_pickle=False`) |

## Arquitectura y entrenamiento

No se describe una arquitectura de red neuronal en la información disponible. El repositorio contiene primitivas de compresión: un codebook hexagonal de 64 puntos en 2D sobre la retícula Weyl-A2 (`weyl_a2_codebook_64.safetensors`, 600 bytes) y una receta de cuantización INT4 con grupo de 64 basada en AWQ con escalado equilibrado por la raíz cuadrada del cociente entre el RMS de activaciones y el RMS de pesos.

Los ficheros JSON documentan resultados de la etapa 2 del experimento Exp 12 Alpha con `t == 0`: condicionamiento del text encoder (`exp12_s2_te_conditioning_results.json`), resultados de AWQ sobre text encoder y VAE (`exp12_s2_te_vae_awq_results.json`) y recibos de falsificación de `flat_projection_gate`. No se especifican volúmenes de datos de entrenamiento, composición del dataset ni procesos de RLHF o DPO, porque el artefacto no es un modelo entrenado con esos procedimientos.

## Capacidades

- No es un modelo generativo: no se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- Aporta un codebook cuantizado de 64 puntos en retícula hexagonal Weyl-A2 en formato safetensors.
- Aporta una receta de cuantización INT4-g64 con AWQ equilibrado aplicable a text encoders y VAE.
- Incluye recibos de falsificación de `flat_projection_gate` y resultados de condicionamiento del text encoder en etapa 2.
- Integración prevista con ComfyUI en la carpeta `text_encoders`.
- Garantía de ausencia de pickle en todos los binarios declarados.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de recetas de cuantización INT4: usar `balanced_awq_and_weyl_a2_recipe.json` como referencia para reproducir el escalado `sqrt(act_rms/w_rms)` con grupo de 64 en text encoders y VAE propios.
- Integración en ComfyUI: colocar los artefactos en la carpeta `text_encoders` para probar el codebook y la receta dentro de un flujo de trabajo de generación de imagen.
- Auditoría de seguridad de pesos: aprovechar la garantía de carga sin pickle (`allow_pickle=False`) en pipelines que exigen verificación de binarios antes de cargarlos.
- Investigación en cuantización geométrica: emplear el codebook hexagonal Weyl-A2 de 64 puntos como punto de partida para experimentos de retículas alternativas a la cuantización escalar uniforme.
- Reproducción de experimentos: los JSON de resultados de etapa 2 permiten contrastar condicionamiento del text encoder y métricas de AWQ frente a nuevas ejecuciones.
- Validación de compuertas de proyección: los recibos de falsificación de `flat_projection_gate` sirven como caso de estudio metodológico sobre cómo documentar hipótesis refutadas.
- Verificación de integridad: el `manifest.json` con prefijos SHA-256 permite comprobar la integridad de los ficheros descargados en entornos de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene un modelo ejecutable con parámetros declarados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: integración en ComfyUI (carpeta `text_encoders`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa 0,9 GB.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría (artefactos de codebook y recetas de cuantización para text encoders y VAE en ComfyUI).

## Limitaciones y advertencias

- La model card declara `certifies_zero_unknowns: false`: el autor no certifica que el resultado esté libre de incógnitas.
- Se trata de un artefacto en etapa alpha (`exp12-alpha`, etapa 2, `t == 0`), sin señal de madurez ni de uso en producción.
- Cero descargas y cero "likes" en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- No se documentan parámetros, contexto, idiomas ni arquitectura de red, por lo que no puede evaluarse su comportamiento como modelo.
- La licencia Apache-2.0 permite uso comercial, pero al no existir un modelo ejecutable documentado, esa permisividad no se traduce en una aplicación concreta conocida.
- Los ficheros de pesos son de tamaño muy reducido (600 bytes el codebook), lo que sugiere que el repositorio contiene primitivas y metadatos, no pesos completos de un modelo.
- No hay información sobre sesgos, alucinación o limitaciones de idioma porque el artefacto no genera texto.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/platonic-te-vae
