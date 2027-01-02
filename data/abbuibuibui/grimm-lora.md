# abbuibuibui/Grimm-Lora

## Resumen

Grimm-Lora es un LoRA de personaje no oficial para Grimm, personaje de la serie *Combatants Will Be Dispatched!*, publicado por el usuario abbuibuibui en Hugging Face. El adaptador esta entrenado sobre el modelo de base AutismMix Pony, una variante de Stable Diffusion XL orientada a ilustracion anime, y se distribuye bajo la libreria diffusers con pesos en formato safetensors.

El repositorio contiene actualmente solo la linea AutismMix Pony, con los pesos alojados en el subdirectorio `autism_pony/`. El autor indica que los ficheros de las lineas WAI/Illustrious y MOSS-Image se anadiran mas adelante en la raiz y en `moss/`, respectivamente, y advierte explicitamente de que los pesos actuales no deben cargarse sobre Illustrious ni MOSS.

Es relevante ahora para quien necesite generar imagenes consistentes del personaje en pipelines de difusion basados en SDXL/Pony: el LoRA codifica una identidad visual concreta (pelo rojo largo y ojos amarillos) y se acompana de una receta de prompting, prompts negativos y ajustes de muestreo documentados por el autor. El repositorio ocupa 3,2 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion XL, linea AutismMix Pony |
| Parametros totales | no disponible (rank 64 / alpha 32; el fichero recomendado E6 ocupa 456.498.564 bytes) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | no disponible (pesos en precision original, sin variantes cuantizadas publicadas) |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 y alpha 32 montado sobre un modelo de difusion de la familia Stable Diffusion XL, en concreto la linea AutismMix Pony. El entrenamiento se realizo sobre 53 imagenes fijas con 3 repeticiones por imagen, durante 7 epocas, acumulando 357 pasos de optimizador. Los pesos se organizan como una serie de checkpoints de epoca: `grimm-000001` a `grimm-000006` corresponden a E1-E6, y el fichero sin numerar `autism_pony/grimm.safetensors` corresponde a E7.

Las leyendas de entrenamiento estan redactadas en prosa en lenguaje natural, sin token de activacion especifico para la vestimenta: la ropa debe describirse en el prompt. La identidad del personaje se fija mediante las etiquetas descriptivas "long red hair, yellow eyes". El autor no documenta en la model card el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, por lo que no hay informacion disponible sobre innovaciones tecnicas adicionales mas alla del propio entrenamiento LoRA.

## Capacidades

- Generacion de imagenes de personaje (Grimm) condicionada por texto, con identidad visual consistente de pelo rojo largo y ojos amarillos.
- Control de vestimenta mediante descripcion en lenguaje natural en el prompt, sin token de outfit dedicado.
- Compatibilidad con prompts negativos detallados para suprimir atributos de otros personajes (pelo blanco, cuernos negros, ojos rojos, heterocromia, etc.).
- Soporte de etiquetas de calidad propias de la familia Pony (`score_9`, `score_8_up`, `score_7_up`, `source_anime`).
- Generacion en resolucion vertical 832x1216 con muestreo Euler a, 24 pasos, CFG 6 y CLIP skip 2, segun la receta del autor.
- Capacidad multilingue limitada a la documentacion (ingles y chino); el prompt de ejemplo esta en ingles.
- No soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento: es un modelo de difusion de imagenes, no un modelo de lenguaje.

## Casos de uso

- Generacion de ilustracion de personaje para proyectos de fan art: el LoRA reproduce la identidad de Grimm con prompts cortos que incluyen el token `grimm` y los descriptores de pelo y ojos, usando la receta de muestreo documentada.
- Creacion de hojas de personaje y variaciones de vestuario: al no existir token de outfit, se pueden generar conjuntos de imagenes cambiando la descripcion de la ropa en el prompt (por ejemplo, "pink coat" o "beige dress") manteniendo fija la identidad.
- Produccion de material para ficcion derivada o webcomics: la consistencia del personaje entre escenas se apoya en el LoRA y en el uso de prompts negativos que eliminan atributos de personajes cercanos de la obra original.
- Integracion en pipelines de difusion programaticos con diffusers: los pesos safetensors se cargan como adaptador LoRA sobre el checkpoint base AutismMix Pony en scripts de generacion por lotes.
- Experimentacion en investigacion sobre adaptadores de bajo rango: el repositorio publica checkpoints por epoca (E1-E7) e hiperparametros (rank 64, alpha 32, 357 pasos), lo que permite estudiar el efecto del numero de epocas en el ajuste de identidad.
- Generacion de retratos y primeros planos: la receta del autor incluye ejemplos de plano de cara en calma, lo que sirve para bancos de imagenes de personaje con encuadre cerrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta tres imagenes de muestra seleccionadas de E6 y advierte de que no constituyen una matriz de evaluacion completa.

## Requisitos de hardware

- El fichero recomendado (E6) ocupa 456.498.564 bytes, aproximadamente 456 MB, y se carga como adaptador sobre el checkpoint base AutismMix Pony, cuyo tamano no se indica en la informacion disponible.
- VRAM estimada para inferencia: no disponible de forma explicita; depende del checkpoint base SDXL/Pony y de la precision de carga, que el autor no detalla.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; no se especifican modelos de GPU probados.
- Opciones de despliegue: la libreria declarada es diffusers; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusion.
- Latencia y throughput: no disponibles; la unica referencia de ejecucion es la receta de muestreo (Euler a, 24 pasos, CFG 6, CLIP skip 2, 832x1216).

## Comparativa con modelos similares

No se dispone de datos de otros LoRA de personaje comparables en la informacion proporcionada (descargas, likes, parametros o rendimiento), por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grimm-Lora (abbuibuibui) | LoRA rank 64 / alpha 32; E6 de 456 MB | no aplica | no disponible | creativeml-openrail-m | Hugging Face, 0 descargas, 0 likes |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos actuales solo son validos para la linea AutismMix Pony; el autor advierte de que no deben cargarse sobre Illustrious ni MOSS.
- El fichero sin numerar `autism_pony/grimm.safetensors` corresponde a E7 y no es el recomendado; el autor recomienda E6 a peso 1.0.
- Riesgo de fuga de atributos de otros personajes: la model card incluye un prompt negativo extenso con rasgos de personajes de la obra (pelo blanco, cuernos negros, ojos rojos, heterocromia, etc.), lo que indica que el modelo puede confundirlos si no se refuerza el negativo.
- Las leyendas de entrenamiento no incluyen token de vestimenta, por lo que la ropa debe describirse explicitamente o el resultado puede no ser el esperado.
- Sesgos y alucinacion: no hay informacion disponible sobre sesgos; en modelos de difusion el riesgo equivale a artefactos anatomicos o fusiones incorrectas de atributos, no evaluadas en la model card.
- Restricciones de licencia: CreativeML OpenRAIL-M impone condiciones de uso responsable y restricciones sobre usos prohibidos; conviene revisar el texto completo antes de uso comercial.
- Es un derivado hecho por fans y no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Cobertura de idiomas limitada a en y zh en la documentacion; no hay evaluacion de prompts en castellano.
- Numero de imagenes de entrenamiento reducido (53), lo que puede limitar la generalizacion a poses y escenarios no vistos.
- El repositorio no registra descargas ni valoraciones, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/Grimm-Lora
- README en chino (referenciado en la model card): `./README_zh.md` dentro del repositorio
- Receta de prompting y prompts negativos: documentados en la model card del repositorio
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
