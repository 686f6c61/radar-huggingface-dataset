# abbuibuibui/ShinoKiryu-Lora

## Resumen
ShinoKiryu-Lora es un LoRA de personaje no oficial que replica a Shino Kiryu, personaje de la serie *Girlfriend, Girlfriend*. Lo publica el usuario abbuibuibui en Hugging Face y esta entrenado sobre la linea AutismMix Pony de Stable Diffusion XL, un modelo base orientado a ilustracion anime. Su proposito es fijar la identidad visual del personaje —cabello plateado, cintas moradas y ojos morados— dentro de ese ecosistema de generacion de imagenes.

El artefacto es un LoRA, no un modelo completo: se aplica sobre checkpoints compatibles con Pony XL y no funciona de forma autonoma. El repositorio ocupa 3,2 GB y contiene una carpeta con los pesos de la linea AutismMix Pony, entrenados con 61 imagenes fijas, 7 epocas y rango 64 con alpha 32.

Es relevante como ejemplo de flujo de trabajo comunitario para personajes: publicacion de varias epocas, recomendacion explicita de un checkpoint (E6 con peso 1.0) y una receta de prompt documentada. El repositorio es muy reciente (creado y actualizado el 30 de diciembre de 2026) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion XL (linea AutismMix Pony), red neuronal convolucional con atencion cruzada en un UNet latente |
| Parametros totales | No disponible (rango 64 / alpha 32 para el adaptador; el archivo E6 recomendado pesa 456 499 564 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a modelos de difusion; el control parcial lo da el limite de tokens del CLIP, no documentado en la informacion) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors en precision completa del adaptador |
| Idiomas soportados | en, zh (prompts en ingles y chino; la model card esta en ambos idiomas) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (archivos `autism_pony/shino-000001.safetensors` a `shino-000006.safetensors` y `autism_pony/shino.safetensors`) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de bajo rango entrenado sobre AutismMix Pony, un checkpoint derivado de SDXL afinado para anime. El entrenamiento usa 61 imagenes fijas con 2 repeticiones, 7 epocas, rango 64, alpha 32 y un total de 315 pasos de optimizador. Las leyendas (captions) estan escritas en prosa en lenguaje natural en lugar de etiquetas sueltas, y la identidad del personaje se describe como cabello plateado, cintas moradas y ojos morados.

No se documenta el uso de RLHF, DPO ni preferencias humanas, algo esperable en un LoRA de difusion. Tampoco se especifica el modelo de texto ni el número de tokens de entrenamiento del checkpoint base. La unica innovacion destacable es organizativa: el autor publica seis checkpoints intermedios (E1 a E6) y un archivo sin numerar que corresponde a E7, advirtiendo de que E6 a peso 1.0 es el recomendado y de que los archivos no deben cargarse sobre Illustrious ni MOSS, lineas reservadas para carpetas futuras todavia no publicadas.

## Capacidades
- Generacion de imagenes de personaje con identidad consistente (cabello plateado, cintas moradas, ojos morados) mediante la palabra clave `shino`.
- Control de vestuario por descripcion textual explicita; no existe token separado para la ropa.
- Compatibilidad con prompts de estilo Pony, incluyendo el prefijo de puntuacion `score_9, score_8_up, score_7_up, source_anime`.
- Aceptacion de prompts negativos detallados para bloquear estilos y rasgos no deseados (por ejemplo `source_pony`, `source_furry`, `purple twintails`, `pink hair`).
- Generacion a resoluciones SDXL como 832×1216 con muestreador Euler ancestral, 24 pasos, CFG 6 y CLIP skip 2.
- Soporte de prompts en ingles y chino segun los metadatos del repositorio.
- No dispone de tool calling, agentes, modo pensamiento, vision de entrada ni audio; es un modelo estrictamente texto-a-imagen.

## Casos de uso
- Ilustracion de personaje para fan art: aplicar E6 a peso 1.0 sobre AutismMix Pony y usar la receta documentada para obtener retratos consistentes de Shino Kiryu.
- Fichas y material promocional de una obra amateur: generar variantes de vestuario (delantal, ropa de calle) cambiando solo la descripcion de la prenda, sin reentrenar el LoRA.
- Composicion de escenas de varias tomas con un mismo personaje: mantener la identidad mediante la palabra `shino` mientras se cambia el entorno y la pose en el prompt.
- Pruebas de comparacion de epocas: los archivos E1 a E7 permiten evaluar en que punto de entrenamiento el sobreajuste empieza a dominar la fidelidad al personaje.
- Integracion en flujos `diffusers` en Python para generacion por lotes de imagenes en un entorno de pruebas, dado que la libreria declarada es diffusers.
- Base para LoRAs derivados o fusiones en la comunidad Pony: el rango 64 y las 61 imagenes documentadas sirven de referencia reproducible para entrenar otros personajes en la misma linea.
- Demostracion tecnica de captions en prosa frente a etiquetas: util para investigar como afecta el formato de leyenda a la fidelidad de identidad en LoRA de SDXL.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye dos imagenes de muestra de E6 generadas con 832×1216, Euler a, 24 pasos, CFG 6 y CLIP skip 2, y aclara que no constituyen una matriz de evaluacion completa. Tampoco se reportan FID, CLIP score ni metricas de similitud de identidad.

## Requisitos de hardware
- VRAM para inferencia: no disponible de forma explicita; depende del checkpoint base SDXL sobre el que se cargue el LoRA. Un SDXL a precision fp16 suele moverse en torno a 8-10 GB de VRAM, y el adaptador E6 anade menos de 0,5 GB al proceso.
- El archivo recomendado pesa 456 499 564 bytes; el repositorio completo ocupa 3,2 GB por la presencia de siete checkpoints intermedios.
- GPU recomendadas: no hay lista del autor. Por el tipo de modelo, caben en GPU de consumo con al menos 12 GB (por ejemplo RTX 3060 de 12 GB, RTX 4070, RTX 4080, RTX 4090) usando fp16, y en GPU de datacenter (A100, H100) sin problema.
- Opciones de despliegue: `diffusers` es la libreria declarada y la unica soportada de forma explicita en la informacion disponible. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a SDXL, ni se confirma el uso en Automatic1111, ComfyUI o Forge.
- Latencia y throughput: no disponible. No se publican tiempos de generacion ni imagenes por segundo.
- Restriccion importante de carga: no cargar los archivos de `autism_pony/` sobre Illustrious ni MOSS; solo sobre checkpoints de la linea AutismMix Pony o compatibles.

## Comparativa con modelos similares
No se dispone de datos sobre LoRAs alternativos del mismo personaje ni de resultados comparativos con otros adaptadores de la linea Pony; se indica "no disponible" en lugar de estimar valores.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShinoKiryu-Lora (este) | LoRA sobre SDXL Pony | rango 64 / alpha 32; archivo E6 de 456 MB | No aplica | creativeml-openrail-m | Hugging Face, repo de 3,2 GB |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Es un derivado no oficial hecho por fans; los derechos del personaje y de la obra original siguen siendo de sus titulares, y el autor lo declara expresamente.
- La licencia creativeml-openrail-m impone restricciones a la redistribucion y al uso comercial: hay que revisar sus clausulas antes de cualquier uso en produccion o en productos de pago.
- No hay resultados de evaluacion publicados: las dos imagenes mostradas son una seleccion del autor, no una matriz de pruebas, por lo que el sobreajuste y la deriva de identidad no estan medidos.
- El archivo sin numerar `autism_pony/shino.safetensors` corresponde a E7 y el propio autor advierte de que no es el recomendado; usarlo sin comprobarlo puede degradar la fidelidad.
- No existe token especifico para la ropa: si no se describe la prenda en el prompt, la salida puede heredar rasgos del set de entrenamiento.
- Los prompts con ojos cerrados deben omitir el color de ojos; mantenerlo puede introducir rasgos contradictorios.
- Los pesos solo estan entrenados para la linea AutismMix Pony; cargarlos en Illustrious o MOSS, o en checkpoints SDXL genericos, produce resultados incorrectos.
- El repositorio es muy reciente y no tiene descargas ni likes registrados, por lo que no hay validacion de la comunidad sobre su calidad o estabilidad.
- El modelo solo cubre generacion de imagenes: no procesa texto, no razona, no ejecuta herramientas y no gestiona contexto conversacional.
- La documentacion no detalla la composicion del dataset de 61 imagenes, de modo que no se puede evaluar la diversidad de poses, iluminacion o encuadre usada en el entrenamiento.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/abbuibuibui/ShinoKiryu-Lora
- README en chino mencionado en la model card: ./README_zh.md (relativo al repositorio; no se ha verificado el enlace absoluto)
- Imagenes de muestra citadas en la model card: ./showcase_autism_pony/09_apron.png y ./showcase_autism_pony/15_no_outfit_token.png (rutas relativas al repositorio)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
