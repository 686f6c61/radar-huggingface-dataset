# MoonForest/doodle-t2i-v6

## Resumen
MoonForest/doodle-t2i-v6 es un modelo de generacion de imagenes texto-a-imagen especializado en dibujos tipo doodle, desarrollado por el usuario MoonForest y publicado en Hugging Face el 30 de diciembre de 2026. El repositorio esta orientado a un uso ligero: se distribuye en formato ONNX cuantizado a int4 y ocupa aproximadamente 0,1 GB, lo que apunta a despliegue en entornos con recursos limitados.

El modelo se etiqueta con el pipeline text-to-image y la categoria doodle, y su licencia es CreativeML OpenRAIL++-M, la misma familia de licencias abiertas con restricciones de uso que emplean modelos como Stable Diffusion 2. Es relevante ahora por su combinacion de cuantizacion agresiva int4, formato ONNX portable y acceso restringido (gated), aunque la informacion publica disponible es muy escasa: no se documentan parametros, arquitectura concreta, datos de entrenamiento ni benchmarks.

No se ha publicado en la informacion disponible ningun detalle sobre el tamano de parametros, la longitud de contexto (no aplica en generacion de imagen, pero no se indica resolucion soportada) ni la composicion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo texto-a-imagen; el repo solo indica pipeline text-to-image y formato ONNX) |
| Parametros totales | No disponible (repo de 0,1 GB; el peso exacto en int4 no se detalla) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 (según tag del repositorio); no se indican otras variantes |
| Idiomas soportados | no disponible |
| Licencia | creativeml-openrail-plus-plus-m |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La informacion publica no especifica la arquitectura interna del modelo. Los tags indican que es un modelo text-to-image orientado a estilo doodle, empaquetado como ONNX y cuantizado a int4. No hay datos sobre el numero de capas, tipo de backbone (UNet, DiT, etc.), resolucion nativa ni mecanismo de condicionamiento textual.

Tampoco se documentan el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO u otra tecnica de ajuste. No hay innovaciones tecnicas descritas en la model card accessible desde la informacion proporcionada.

## Capacidades
- Generacion de imagenes a partir de texto con enfasis en estilo doodle.
- Probable soporte de prompts descriptivos estandar de text-to-image, aunque no se detalla el modelo de texto condicionante.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta razonamiento multilingue ni idiomas concretos.
- No se indican capacidades especiales como modo thinking, vision, audio o edicion de imagen.
- No se especifican resoluciones de salida soportadas.

## Casos de uso
- Prototipado rapido de ilustraciones doodle en entornos con poca VRAM: al estar cuantizado a int4 y en ONNX, puede ejecutarse en hardware modesto para generar bocetos.
- Generacion de iconos y garabatos para interfaces: el estilo doodle es adecuado para placeholders, avatares o elementos decorativos en apps.
- Despliegue en el navegador o en edge: el formato ONNX con cuantizacion int4 facilita su ejecucion con ONNX Runtime en dispositivos finales.
- Educacion y materiales infantiles: generar ilustraciones sencillas para fichas escolares o cuentos, aprovechando el estilo informal del modelo.
- Testing de pipelines text-to-image: por su tamano reducido (~0,1 GB) sirve como modelo de prueba en CI para validar integraciones de generacion de imagen.
- Generacion de contenido para redes sociales: ilustraciones ligeras y estilizadas para posts, con la advertencia de revisar la licencia OpenRAIL++-M antes de uso comercial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible con precision; por el tamano del repo (0,1 GB en int4) y formato ONNX, es plausible una huella muy reducida, pero no se confirma en la model card.
- GPU recomendadas: no especificadas en la informacion disponible.
- Cabe en GPU de consumo: probablemente si, dado el tamano y la cuantizacion int4, pero no esta confirmado en la documentacion.
- Opciones de despliegue: ONNX Runtime (formato declarado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| MoonForest/doodle-t2i-v6 | no disponible (repo 0,1 GB, int4 ONNX) | no disponible | creativeml-openrail-plus-plus-m | Hugging Face, gated |
| Stable Diffusion 2 / 2.1 | ~865M (UNet) | 512x512 nativo | CreativeML OpenRAIL++-M | Hugging Face, abierto |
| Stable Diffusion 1.5 | ~860M (UNet) | 512x512 nativo | CreativeML OpenRAIL-M | Hugging Face, abierto |
| SDXL | ~3,5B combinado | 1024x1024 nativo | CreativeML OpenRAIL++-M | Hugging Face, abierto |

Nota: la comparativa se ofrece por compartir familia de licencia OpenRAIL; no hay datos de rendimiento del modelo de MoonForest que permitan comparar calidad.

## Limitaciones y advertencias
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia CreativeML OpenRAIL++-M: incluye restricciones de uso (comportamientos prohibidos) y obligaciones de redistribucion; revisar antes de uso comercial.
- Ausencia de datos tecnicos: no se documentan parametros, arquitectura, datos de entrenamiento ni evaluaciones, lo que dificulta evaluar su calidad y riesgos.
- Riesgo de sesgos y alucinacion visual: al no publicarse dataset ni evaluaciones, no se puede estimar el sesgo ni la fidelidad al prompt.
- Idiomas no declarados: no se especifica que idiomas entiende el prompt.
- Repositorio con 0 descargas y 0 likes: modelo sin validacion por la comunidad en la informacion disponible.
- Cuantizacion int4: puede degradar la calidad frente a pesos en mayor precision; no se ofrecen variantes no cuantizadas.

## Enlaces
- Hugging Face: https://huggingface.co/MoonForest/doodle-t2i-v6
