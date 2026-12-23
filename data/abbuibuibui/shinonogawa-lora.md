# abbuibuibui/ShinonOgawa-Lora

## Resumen

ShinonOgawa-Lora es un LoRA de personaje no oficial para Shinon Ogawa, personaje de la obra *Hibi wa Sugiredo Meshi Umashi*, entrenado sobre la base AutismMix Pony (una variante de Stable Diffusion XL orientada a estilos anime). Lo publica el usuario abbuibuibui en Hugging Face bajo la licencia CreativeML OpenRAIL-M. El repositorio contiene únicamente la rama AutismMix Pony, con los pesos dentro del directorio `autism_pony/`, y el autor advierte de que no deben cargarse sobre Illustrious ni MOSS.

El modelo resuelve un problema muy concreto: la generación consistente de un personaje concreto (pelo naranja claro, ojos marrones, horquillas) dentro de pipelines de difusión SDXL. Se entrenó con 63 imágenes fijas, 2 repeticiones, 7 épocas y un rango LoRA de 64 con alpha 32, lo que da unos 221 pasos de optimización. El archivo recomendado es `shinon_ogawa-000006.safetensors` (época 6, 456 520 292 bytes), y las imágenes de muestra se generaron con AutismMix Confetti a 832×1216, Euler a, 24 pasos, CFG 6 y CLIP skip 2.

Es relevante ahora porque los LoRA de personaje sobre bases Pony/SDXL siguen siendo el mecanismo estándar para fijar identidades visuales sin reentrenar el modelo base completo, y este repositorio documenta de forma inusualmente explícita la receta, el hash SHA-256 del archivo recomendado y las limitaciones de linaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion XL (linaje AutismMix Pony); red de difusion latente con adaptadores de bajo rango |
| Parametros totales | No disponible (LoRA con rango 64 y alpha 32; el archivo recomendado pesa 456 520 292 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion de imagenes, no de texto) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (en) y chino (zh) en la documentacion y las etiquetas; los prompts de muestra estan en ingles |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de bajo rango (rank 64, alpha 32) aplicado sobre un modelo base de la familia SDXL, en concreto la linea AutismMix Pony. No es un modelo de lenguaje ni un transformer autoregresivo: es un modulo de difusion que modifica los pesos de atencion del UNet/base SDXL para incorporar la identidad visual del personaje. El repositorio incluye siete checkpoints de época: `shinon_ogawa-000001` a `shinon_ogawa-000006` (E1 a E6) y un archivo sin numerar `autism_pony/shinon_ogawa.safetensors` que corresponde a E7 y que el autor marca explicitamente como no recomendado.

El entrenamiento uso 63 imagenes fijas con 2 repeticiones, 7 epocas y aproximadamente 221 pasos de optimizacion. Las leyendas (captions) estan redactadas en prosa en lenguaje natural, no en etiquetas sueltas, y no existe un token separado para la ropa: la vestimenta debe describirse en el prompt. Los prompts con ojos cerrados omiten el color de ojos. La receta recomendada usa la secuencia de activacion `score_9, score_8_up, score_7_up, source_anime, 1girl, solo, shinon_ogawa, light orange hair, brown eyes, hairclips` junto con un prompt negativo extenso que excluye `source_pony`, `source_furry`, monocromo, personajes masculinos y varios colores de pelo y ojos alternativos.

## Capacidades

- Generacion de imagenes de un personaje concreto (Shinon Ogawa) sobre modelos base SDXL del linaje Pony, con identidad visual verificada: pelo naranja claro, ojos marrones y horquillas.
- Control de atributos mediante prompt en lenguaje natural: ropa, encuadre (close-up), pose (mirando a un lado, saludando) y expresion.
- Compatibilidad con la convencion de scoring de Pony (`score_9`, `score_8_up`, `score_7_up`, `source_anime`).
- Funciona como adaptador cargable con la libreria `diffusers` sobre el checkpoint base correspondiente.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente, vision ni audio: es exclusivamente un modelo de difusion de imagenes.
- No hay modo de pensamiento ni etiquetas think: no aplica a este tipo de modelo.

## Casos de uso

- Ilustracion de fan art del personaje: cargar el LoRA E6 con peso 1.0 sobre AutismMix Pony/Confetti y usar la receta documentada para obtener retratos consistentes del personaje en distintos encuadres.
- Generacion de hojas de personaje (character sheets): variar pose, ropa y expresion en el prompt manteniendo la identidad fijada por el trigger `shinon_ogawa` y los atributos de pelo y ojos.
- Creacion de material para proyectos derivados no comerciales: el LoRA permite producir ilustraciones de un personaje concreto sin reentrenar la base, util en dojinshi, visual novels o prototipos de animacion.
- Integracion en pipelines de generacion por lotes con `diffusers`: al ser un safetensors estandar, puede cargarse mediante `load_lora_weights` en scripts de inferencia automatizada con parametros fijos (832×1216, Euler a, 24 pasos, CFG 6, CLIP skip 2).
- Prototipado de estilos y poses sobre la base Pony: sirve como referencia de como se comporta un LoRA de rango 64 entrenado con pocas imagenes (63) y leyendas en prosa.
- Experimentacion en investigacion sobre adaptadores de bajo rango: el repositorio publica el hash SHA-256 del checkpoint recomendado y el numero de pasos, lo que facilita la reproducibilidad de comparativas entre epocas (E1-E7).
- Generacion de imagenes de muestra para documentacion o catalogos de personajes, siempre que se respeten los derechos del personaje y de la obra original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Al ser un LoRA sobre SDXL, los requisitos son los del modelo base SDXL (tipicamente 8-12 GB en fp16 con optimizaciones, mas el pequeno sobrecoste del adaptador); esta cifra es una estimacion general de la familia SDXL, no un dato publicado para este LoRA.
- GPU recomendadas: no disponible. Por la familia del modelo base, cabria esperar ejecucion en GPUs consumer de gama alta (RTX 3090, RTX 4090) y en GPUs de datacenter (A100, H100), pero el autor no documenta requisitos.
- Cabe en GPU consumer: previsiblemente si, en GPUs con 8 GB o mas de VRAM, aunque no esta confirmado en la informacion disponible.
- Opciones de despliegue: `diffusers` (libreria declarada en el repositorio). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponible. La receta de muestra usa 24 pasos con Euler a, CFG 6 y CLIP skip 2 a 832×1216, pero no se publican tiempos.

## Comparativa con modelos similares

No se dispone de datos de otros LoRA de personaje comparables en la informacion proporcionada (ni parametros, ni benchmarks, ni recetas de terceros). La comparativa se limita a los propios checkpoints del repositorio:

| Checkpoint | Epoca | Recomendado | Tamano | Notas |
|---|---|---|---|---|
| `autism_pony/shinon_ogawa-000001.safetensors` | E1 | No | No disponible | Primera epoca |
| `autism_pony/shinon_ogawa-000002.safetensors` | E2 | No | No disponible | - |
| `autism_pony/shinon_ogawa-000003.safetensors` | E3 | No | No disponible | - |
| `autism_pony/shinon_ogawa-000004.safetensors` | E4 | No | No disponible | - |
| `autism_pony/shinon_ogawa-000005.safetensors` | E5 | No | No disponible | - |
| `autism_pony/shinon_ogawa-000006.safetensors` | E6 | Si (peso 1.0) | 456 520 292 bytes | SHA-256 `5fd4c3a5bcc52c17072cc7032e86b5692d5376e870241039fad13d34be21b182` |
| `autism_pony/shinon_ogawa.safetensors` | E7 | No | No disponible | El autor indica explicitamente que no es el archivo recomendado |

## Limitaciones y advertencias

- El repositorio solo contiene la rama AutismMix Pony. El autor advierte de que los archivos no deben cargarse sobre Illustrious ni sobre MOSS; los pesos de WAI/Illustrious y MOSS-Image se anuncian para el futuro pero no estan presentes.
- Es un derivado hecho por fans, no un producto oficial: los derechos del personaje y de la obra original siguen siendo de sus titulares.
- Licencia CreativeML OpenRAIL-M: incluye restricciones de uso (uso responsable y prohibiciones de aplicaciones daninas) que deben revisarse antes de cualquier despliegue, incluido el uso comercial.
- Riesgo de sobreajuste y de deriva de estilo: el entrenamiento es muy corto (63 imagenes, 7 epocas, ~221 pasos) y la evaluacion publicada se limita a tres imagenes seleccionadas de E6, no a una matriz completa.
- Dependencia fuerte de la receta: la calidad depende del prompt de activacion, del prompt negativo extenso y de los parametros de muestreo documentados (832×1216, Euler a, 24 pasos, CFG 6, CLIP skip 2). Cambiar la base o los parametros puede degradar el resultado.
- No hay token para la ropa: la vestimenta debe describirse en el prompt, lo que anade variabilidad.
- Sesgos conocidos: no disponibles. Al ser un LoRA de personaje anime entrenado con 63 imagenes, es previsible un sesgo hacia los encuadres y poses presentes en el dataset de entrenamiento, aunque el autor no lo documenta.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe el riesgo de generar atributos del personaje inconsistentes fuera de la distribucion de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en produccion.
- El campo `pipeline` figura como no disponible en los metadatos de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abbuibuibui/ShinonOgawa-Lora
- Documentacion en chino citada en la model card: `./README_zh.md` (relativa al repositorio)
- Directorio de pesos de la rama Pony: `autism_pony/` (relativo al repositorio)
- Imagenes de muestra: `showcase_autism_pony/` (relativo al repositorio)
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios de codigo o demos.
