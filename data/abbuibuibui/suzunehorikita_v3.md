# abbuibuibui/suzunehorikita_v3

## Resumen

Suzune Horikita v3 es un LoRA de personaje de caracter fan-made, no oficial, que representa a Suzune Horikita, personaje de la serie *Classroom of the Elite*. Lo publica el usuario abbuibuibui en Hugging Face bajo licencia MIT. El repositorio contiene en realidad dos linajes de pesos distintos: en la raíz, un LoRA para la familia SDXL/Illustrious entrenado sobre el modelo base WAI-Illustrious-SDXL-v170; en el subdirectorio `moss/`, un LoRA independiente entrenado sobre MOSS-Image Base. Ambos linajes no son intercambiables y requieren modelos base y recetas de prompt diferentes.

El objetivo del modelo es fijar la identidad visual del personaje (pelo negro, ojos rosa-purpura, trenza lateral y accesorio blanco) y permitir generar retratos, cuerpos completos y escenas con fondos complejos manteniendo la consistencia facial y de vestuario. No es un modelo de lenguaje ni un modelo generativo de propósito general: es un adaptador de bajo rango que se aplica sobre un difusor de texto a imagen ya existente.

La versión v3 destaca por incluir una evaluación comparativa explícita entre los checkpoints E3, E4 y E6 del linaje SDXL, con 120 salidas directas sobre diez escenarios fijos y cuatro intensidades de LoRA (0,4, 0,6, 0,8 y 1,0). El checkpoint recomendado es E4 para el linaje SDXL y E9 a fuerza 1,0 para el linaje MOSS-Image. El repositorio ocupa 2,2 GB e incluye pesos, previsualizaciones y matrices de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre difusor SDXL en el linaje raíz; LoRA sobre MOSS-Image en el subdirectorio `moss/` |
| Parametros totales | No disponible (adaptador LoRA; el fichero E9 del linaje MOSS pesa 148.765.024 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible de forma explícita; pesos en safetensors, compatibles con el flujo habitual de kohya-ss |
| Idiomas soportados | No disponible (los prompts se documentan en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El linaje principal es un LoRA de personaje para SDXL, entrenado con la librería kohya-ss sobre el modelo base WAI-Illustrious-SDXL-v170, una variante de la familia Illustrious orientada a ilustración y anime. El repositorio incluye tres checkpoints del linaje SDXL: `Suzune_Horikita_Q-000004.safetensors` (E4, recomendado), `Suzune_Horikita_Q-000003.safetensors` (E3, alternativa) y `Suzune_Horikita_Q-000006.safetensors` (E6, alternativa). El dataset de entrenamiento se referencia como `abbuibuibui/suzunehorikita_dataset`; no se detallan el número de imágenes, la composición ni si hubo regularización o captioning específico.

El subdirectorio `moss/` contiene un segundo linaje entrenado sobre MOSS-Image Base, con checkpoints E1 a E9 numerados del `-000001` al `-000009` y un fichero sin numerar `suzune_horikita.safetensors` que corresponde a E10. El recomendado es E9, con SHA-256 `46c5de67915f94771474ea7a4c3469be165e19c2ff754e649d2cb89beaa61e6a`. Las previsualizaciones de este linaje se renderizaron sobre MOSS Cat Tower v2 en bf16, con sampler Euler, 50 pasos, CFG 3, shift 5, SLG skip 22/24/26 y lienzo de 1088×1456. La evaluación del linaje SDXL se hizo comparando identidad, estabilidad de perfil, proporción de cuerpo completo, respuesta al vestuario, integración en escena y aislamiento del trigger.

## Capacidades

- Generación de imágenes de personaje con identidad consistente: pelo negro, ojos rosa-purpura, trenza lateral y accesorio blanco.
- Retratos frontales, vistas a tres cuartos y perfiles con estabilidad facial a fuerzas medias (0,6-0,8).
- Cuerpo completo con respuesta a vestuario: uniforme escolar, ropa casual y otras combinaciones descritas en el prompt.
- Integración en escenas con fondos complejos y poses variadas, como sentada en una biblioteca o exteriores recargados.
- Aislamiento de trigger: sin la palabra de activación, el modelo no fuerza la aparición del personaje, lo que evita contaminar generaciones ordinarias.
- Control de intensidad mediante peso del LoRA, con trade-off entre fijación de identidad y flexibilidad de composición.
- Dos linajes independientes: uno para SDXL/Illustrious y otro para MOSS-Image, con recetas de prompt separadas.

## Casos de uso

- Ilustración de fan art de personaje: aplicar el LoRA a 0,6 sobre WAI-Illustrious-SDXL-v170 para generar retratos consistentes de Suzune Horikita en distintos encuadres sin reentrenar.
- Creación de fichas de personaje para proyectos narrativos: producir un conjunto de imágenes coherentes (retrato, perfil, cuerpo completo, escena) que mantengan la misma identidad visual a lo largo de una biblia de personaje.
- Pruebas de vestuario y diseño: variar la descripción de ropa en el prompt (uniforme escolar, casual, chándal rojo) manteniendo el rostro y el peinado, útil para explorar diseños antes de encargar arte final.
- Composición de escenas para cómic o novela ligera: usar el checkpoint E4 con fondos complejos y poses concretas para generar viñetas preliminares con el personaje integrado en el entorno.
- Comparación de checkpoints en flujos de trabajo de entrenamiento: el repositorio incluye matrices de evaluación E3/E4/E6 a cuatro fuerzas, lo que sirve como referencia para calibrar pesos y decidir qué checkpoint usar en producción.
- Integración en pipelines de generación por lotes: al ser un LoRA en safetensors compatible con kohya-ss, se puede cargar en herramientas como ComfyUI o Automatic1111 para generar variaciones masivas de un mismo personaje con seeds y prompts controlados.
- Experimentación con el linaje MOSS-Image: para usuarios que trabajen con MOSS Cat Tower v2, el checkpoint E9 a fuerza 1,0 ofrece una alternativa fuera de la familia SDXL con su propia receta de prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos en la información disponible. La model card aporta una evaluación cualitativa comparativa del linaje SDXL, resumida a continuación:

| Candidato | Resultado observado | Decisión |
|---|---|---|
| E3 | Usable, pero con más variación de rostro y vestuario entre escenas | Alternativa |
| E4 | Identidad más consistente en retrato, perfil, cuerpo completo, sentada y fondos complejos | Publicación recomendada |
| E6 | Sin mejora clara sobre E4; menos consistente en algunos perfiles y cuerpos completos limpios | Alternativa |

La evaluación se realizó con 120 salidas directas sobre diez escenarios fijos y cuatro intensidades (0,4, 0,6, 0,8 y 1,0), sin retoque de imágenes. No se proporcionan métricas numéricas como FID, CLIP score ni similitud facial.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para el LoRA. Al aplicarse sobre SDXL, el requisito lo marca el modelo base; WAI-Illustrious-SDXL-v170 en precisión completa requiere del orden de 10-12 GB de VRAM para inferencia, y menos con cuantización o con técnicas de offload.
- GPU recomendadas: no disponibles en la información proporcionada. Para SDXL en general se usan GPU con 8-24 GB de VRAM; el LoRA en sí añade una sobrecarga mínima.
- GPU de consumo: el LoRA es ligero (el fichero E9 del linaje MOSS pesa unos 149 MB), por lo que el límite práctico lo impone el modelo base, no el adaptador.
- Opciones de despliegue: al estar en formato safetensors y usar la librería kohya-ss, es compatible con flujos de Stable Diffusion como ComfyUI, Automatic1111 y scripts basados en diffusers; para el linaje MOSS-Image se requiere el ecosistema correspondiente a MOSS Cat Tower v2.
- Latencia y throughput: no disponibles. Dependen del modelo base, la GPU, el sampler, los pasos y la resolución; la model card documenta 50 pasos, CFG 3 y lienzo 1088×1456 para las previsualizaciones del linaje MOSS.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, se puede comparar con otros LoRA de personaje para SDXL/Illustrious, pero no se han facilitado cifras de esos modelos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Suzune Horikita v3 (linaje SDXL) | No disponible (LoRA) | No aplica | Evaluación cualitativa E3/E4/E6 | MIT | Hugging Face |
| Suzune Horikita v3 (linaje MOSS) | No disponible (LoRA) | No aplica | E9 recomendado a 1,0 | MIT | Hugging Face |
| Otros LoRA de personaje SDXL | No disponible | No aplica | No disponible | Variable | No disponible |

## Limitaciones y advertencias

- Es un LoRA de personaje, no un modelo de estilo general; no está pensado para generar estilos artísticos amplios.
- Los resultados dependen del modelo base, el sampler, el prompt y la resolución; la evaluación se hizo únicamente con WAI Illustrious SDXL v170 y puede no transferirse a otros bases.
- Los dos linajes del repositorio no son intercambiables: cargar los pesos de `moss/` sobre WAI Illustrious o reutilizar la receta de prompt de SDXL produce resultados incorrectos.
- La fuerza del LoRA por encima de 0,8 puede reducir la flexibilidad de vestuario y composición; se recomienda empezar en 0,6.
- Riesgo de sobreajuste al personaje y de contaminación de generaciones si se usa el trigger de forma inadvertida, aunque la model card documenta aislamiento del trigger en las pruebas de control.
- No se documentan sesgos demográficos ni de representación; al ser un personaje de anime, el modelo reproduce los sesgos estilísticos del dataset de entrenamiento, no detallado.
- Riesgo de alucinación visual: el modelo puede generar detalles inconsistentes del personaje (accesorios, trenza, color de ojos) a fuerzas bajas o en composiciones complejas.
- Licencia MIT para los pesos, pero los derechos del personaje pertenecen a sus titulares; el uso comercial de la imagen del personaje puede estar restringido por derechos de autor y de marca, independientemente de la licencia del LoRA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria adicional.
- No se especifican idiomas soportados ni se documenta el número de imágenes del dataset, lo que limita la reproducibilidad del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/suzunehorikita_v3
- Dataset: https://huggingface.co/datasets/abbuibuibui/suzunehorikita_dataset
- README en chino: https://huggingface.co/abbuibuibui/suzunehorikita_v3/blob/main/README_zh.md
- Modelo base del linaje SDXL: WAI-Illustrious-SDXL-v170 (no se proporciona enlace directo)
- Modelo base del linaje MOSS: MOSS-Image Base y MOSS Cat Tower v2 (no se proporcionan enlaces directos)
