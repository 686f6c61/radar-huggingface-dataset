# hotdogs/Qwen-Image-2.1-Gufeng-Xianxia-REDQW21

## Resumen

Qwen-Image-2.1-Gufeng-Xianxia-REDQW21 es un checkpoint de difusion para generacion de imagenes en texto-a-imagen, publicado por el usuario hotdogs como derivado no oficial de Qwen-Image-2.1. Se distribuye en dos formatos: BF16 y un cuantizado INT8 nativo de ComfyUI (INT8 ConvRot-256), con un LoRA de estilo gongbi/xianxia fusionado en los pesos a fuerza 0.5.

El modelo no parte de los pesos oficiales de Qwen, sino del checkpoint comunitario base `Qwen2.1_redqw_UNLOCKEDV2_bf16.safetensors`, alojado en `taurusduan/Qwen2.1_REDQW21_UNLOCKED_v2_GGUF`, sobre el que se ha realizado el merge con el LoRA. El resultado es un modelo especializado en ilustracion de inspiracion china clasica: retratos verticales, hanfu, caligrafia y sellos rojos.

Es relevante porque permite reproducir de forma local (via diffusers o ComfyUI) un estilo artistico muy concreto sin cargar dos modelos separados, y porque el cuantizado INT8 ConvRot-256 reduce el peso del repo a 21.5 GB en disco. El autor advierte explicitamente que el codificador de texto (text encoder) y el VAE no estan incluidos: deben obtenerse por separado de Qwen-Image-2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo de difusion (familia Qwen-Image-2.1); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | BF16 e INT8 ConvRot-256 (nativo de ComfyUI) |
| Idiomas soportados | no disponible (prompts de ejemplo en ingles con caracteres chinos en texto renderizado) |
| Licencia | qwen-research (campo `license: other`, `license_name: qwen-research`) |
| Formato de pesos | safetensors (diffusers / ComfyUI); repositorio de 21.5 GB |

## Arquitectura y entrenamiento

Se trata de un modelo de difusion texto-a-imagen de la familia Qwen-Image-2.1. La informacion proporcionada no detalla el numero de parametros, la variante concreta de difusion (U-Net o transformer de difusion), el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

El proceso de obtencion es un merge de pesos: se parte de `Qwen2.1_redqw_UNLOCKEDV2_bf16.safetensors` (REDQW21 UNLOCKED v2 BF16, del repositorio `taurusduan/Qwen2.1_REDQW21_UNLOCKED_v2_GGUF`) y se fusiona el LoRA de estilo Gufeng/Xianxia a fuerza 0.5. El autor indica explicitamente que el merge no se hizo contra los pesos oficiales de `Qwen/Qwen-Image-2.1`. No se aportan datos sobre RLHF, DPO ni tecnicas de alineacion.

Una innovacion practica frente a la distribucion habitual es la presencia de un checkpoint INT8 ConvRot-256 directamente cargable en ComfyUI, sin necesidad de cuantizar manualmente. No se especifica si el cuantizado fue realizado tras el merge o por separado, aunque el repositorio describe el INT8 como variante del mismo modelo fusionado.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline `text-to-image`), con encuadres verticales de 3:4 usados en los ejemplos (896x1184, ~1 megapixel).
- Estilo artistico gongbi/xianxia fusionado: lineas finas de estilo gongbi combinadas con pintura digital suave, paletas de marfil, blanco perla, gris nube y dorado champan.
- Renderizado de caracteres chinos en la imagen: los prompts de ejemplo piden caligrafia a pincel de personajes como 西施, 楊玉環 y 洛神 en una esquina, ademas de sellos rojos (vermilion seal stamp), lo que indica capacidad de generar texto chino integrado en la composicion.
- Control de composicion mediante prompt: composicion vertical, iluminacion difusa desde la esquina superior izquierda, niebla tenue, postura del sujeto y detalles de indumentaria.
- Prompt negativo soportado (en los ejemplos: `error , bad , jpg `).
- Compatibilidad declarada con diffusers y ComfyUI, incluido el muestreo con sampler `res_multistep`, scheduler `simple`, 25 pasos y CFG 1.0.
- No hay informacion sobre vision, audio, tool calling, agentes ni razonamiento multi-paso: es un generador de imagenes, no un modelo multimodal generativo de texto.

## Casos de uso

- Ilustracion editorial de tematica china: generar portadas y cabeceras con retratos de estilo hanfu para articulos, libros o revistas, aprovechando que el LoRA de estilo esta ya integrado y no requiere cargarlo aparte.
- Diseño de carteles y posts promocionales: los ejemplos del autor son carteles verticales 3:4 con caligrafia y sello, formato directamente utilizable en redes sociales y materiales impresos.
- Conceptualizacion de personajes para ficcion y juegos: iterar sobre diseños de personajes de inspiracion xianxia (vestuario, paleta, pose) en local, con semillas fijas para mantener la consistencia entre variantes.
- Arte para merchandasing y productos culturales: generar laminas, marcapaginas o postales con motivos de personajes historicos o mitologicos chinos, con la paleta y el estilo controlados por prompt.
- Prototipado rapido en pipelines de diseño: integrar el checkpoint en ComfyUI con el formato INT8 ConvRot-256 para generar variantes en entornos con VRAM limitada, y seleccionar las mejores antes de un acabado manual.
- Investigacion en fine-tuning y merge de LoRA: servir como punto de partida o referencia reproducible de como un merge de LoRA a fuerza 0.5 sobre un checkpoint de la comunidad de Qwen-Image-2.1 afecta al estilo y a la fidelidad al prompt.
- Generacion de fondos tematicos: crear fondos de paisaje (niebla, petalos, luz difusa) para presentaciones o material audiovisual, usando el mismo modelo sin necesidad de un LoRA de paisaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta tres imagenes de demostracion generadas con el checkpoint INT8 ConvRot-256, junto con los prompts, el prompt negativo, la resolucion, los pasos, el CFG, el sampler, el scheduler y las semillas utilizadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio ocupa 21.5 GB en disco y se ofrecen dos variantes, BF16 e INT8 ConvRot-256. A titulo orientativo, un modelo de difusion de esta familia en BF16 suele requerir por encima de 16-24 GB de VRAM para inferencia a resolucion de ~1 megapixel, y la variante INT8 reduce esa cifra; el dato exacto no figura en la informacion proporcionada.
- GPU recomendadas: no disponibles. Por el peso del repositorio, caben esperar tarjetas de gama alta (A100, H100, RTX 4090) para BF16, y la variante INT8 como opcion para GPUs consumer con menos VRAM.
- Encoder de texto y VAE: deben cargarse por separado desde Qwen-Image-2.1, por lo que el consumo total de VRAM es superior al del checkpoint mostrado.
- Opciones de despliegue: diffusers, ComfyUI (formato nativo INT8 ConvRot-256). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles. Los ejemplos usan 25 pasos con sampler `res_multistep` y scheduler `simple` a 896x1184, pero no se reportan tiempos de generacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen-Image-2.1-Gufeng-Xianxia-REDQW21 (este) | Difusion texto-a-imagen, LoRA de estilo fusionado | no disponible | no aplica | sin benchmarks; 3 demos publicadas | qwen-research | Hugging Face, repo de 21.5 GB |
| `taurusduan/Qwen2.1_REDQW21_UNLOCKED_v2_GGUF` | Modelo base comunitario del que deriva | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| `Qwen/Qwen-Image-2.1` | Modelo oficial de la familia | no disponible | no aplica | no disponible | qwen-research | Hugging Face |
| LoRA Gufeng/Xianxia v3 del autor (sin fusionar) | Adaptador de estilo | no disponible | no aplica | no disponible | no disponible | no disponible |

Nota: la informacion proporcionada no incluye datos de rendimiento ni especificaciones numericas de los modelos comparados, solo sus identificadores y la relacion de dependencia con este checkpoint. No se dispone de alternativas externas verificadas en la busqueda.

## Limitaciones y advertencias

- Derivado no oficial: el autor declara explicitamente que no esta afiliado ni respaldado por Qwen, por los publicadores de REDQW21/FineView ni por el autor del LoRA.
- El merge no se realizo contra los pesos oficiales de Qwen-Image-2.1, sino contra un checkpoint comunitario; pequenos cambios en el modelo base o en el LoRA pueden alterar el resultado.
- No incluye text encoder ni VAE: sin ellos el checkpoint no es utilizable por si solo, y hay que obtenerlos de Qwen-Image-2.1 respetando su licencia.
- Licencia qwen-research: es una licencia de investigacion, con posibles restricciones para uso comercial. Debe revisarse el enlace de licencia del modelo oficial antes de cualquier despliegue en produccion.
- Estilo fusionado fijo: el LoRA de estilo esta integrado a fuerza 0.5, por lo que no es trivial desactivarlo; para generar imagenes fuera del estilo xianxia/gongbi puede ser preferible usar el checkpoint base o el LoRA por separado.
- Riesgo de alucinacion en texto renderizado: los caracteres chinos y la caligrafia son propensos a errores de trazo, aunque los ejemplos muestran resultados correctos en los tres casos publicados.
- Resolucion y formato: los ejemplos son verticales 3:4 a ~1 MP; no hay informacion sobre el comportamiento a otras relaciones de aspecto, resoluciones altas o prompt negativo detallado.
- Idiomas: no se especifican los idiomas soportados; los prompts de ejemplo estan en ingles con caracteres chinos en el texto a renderizar.
- Sin metricas de calidad: no hay benchmarks ni evaluaciones independientes que permitan comparar el modelo frente a alternativas de la misma categoria.
- Repositorio de gran tamano (21.5 GB): requiere espacio en disco y ancho de banda considerables para descargar ambas variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hotdogs/Qwen-Image-2.1-Gufeng-Xianxia-REDQW21
- Modelo base comunitario: https://huggingface.co/taurusduan/Qwen2.1_REDQW21_UNLOCKED_v2_GGUF
- Modelo oficial upstream: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia del modelo oficial: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Prompts de las imagenes de demostracion: https://huggingface.co/hotdogs/Qwen-Image-2.1-Gufeng-Xianxia-REDQW21/blob/main/result/prompts.json
