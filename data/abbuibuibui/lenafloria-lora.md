# abbuibuibui/LenaFloria-Lora

## Resumen

LenaFloria-Lora es un LoRA de personaje no oficial para el modelo de difusion SDXL en su linaje AutismMix Pony, entrenado por el usuario abbuibuibui para representar a Lena Floria, personaje de la serie *Hazure Skill: Kinomi Master*. El repositorio contiene unicamente los pesos de ese linaje bajo la carpeta `autism_pony/`, con ficheros safetensors de aproximadamente 456 MB por checkpoint, y esta pensado para generar ilustraciones de estilo anime del personaje a partir de prompts descriptivos.

El LoRA se entrena sobre AutismMix Pony con un dataset de 63 imagenes fijas, 2 repeticiones por imagen, 7 epocas, rango 64 y alpha 32, lo que suma 315 pasos de optimizador. El autor recomienda de forma explicita el checkpoint `lena_floria-000006.safetensors` (E6) con peso 1.0; el fichero sin numerar del directorio corresponde a E7 y no es la version recomendada.

Su relevancia es limitada y acotada al ambito creativo: se trata de un derivado hecho por fans, con descargas y likes en cero en el momento de la consulta, sin pipeline declarado ni resultados de benchmarks publicados. Es util como ejemplo de LoRA de personaje de bajo coste sobre una base SDXL concreta, pero no tiene aplicaciones de razonamiento, codigo o agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusion sobre SDXL (linaje AutismMix Pony) |
| Parametros totales | no disponible (peso del checkpoint E6: 456.527.916 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de baja graduacion (rank 64, alpha 32) disenado para inyectarse en un modelo de difusion de la familia SDXL. El autor indica que el entrenamiento se hizo sobre AutismMix Pony y que las imagenes de muestra se generaron con AutismMix Confetti. No se proporcionan detalles sobre el optimizador, la tasa de aprendizaje, la resolucion de entrenamiento ni la composicion del dataset mas alla del recuento de 63 imagenes fijas, 2 repeticiones, 7 epocas y 315 pasos totales.

Las leyendas (captions) se escribieron en prosa en lenguaje natural y la identidad del personaje se describe como pelo rubio y ojos rojos. No existe un token separado para la ropa: la prenda debe describirse en el prompt. El repositorio advierte de forma explicita que los pesos actuales solo corresponden al linaje AutismMix Pony y que no deben cargarse sobre Illustrious ni MOSS; el autor indica que los ficheros de esos otros linajes se anadiran mas adelante en la raiz y en la carpeta `moss/`. El fichero E6 recomendado tiene el SHA-256 `2096d34ab63aef443d140e02f1db68029af640a797399adf80fdcf5c9c235d0a`.

## Capacidades

- Generacion de imagenes de estilo anime del personaje Lena Floria a partir de prompts de texto.
- Control de atributos fisicos (pelo rubio, ojos rojos) y de vestuario mediante descripcion en lenguaje natural.
- Composicion de escenas simples: planos medios, poses, mirada a camara o hacia otro lado, ojos cerrados (sin color de ojos en el prompt).
- Estilo encuadrado en la estetica Pony, con etiquetas de calidad tipo `score_9`, `score_8_up`, `score_7_up` y `source_anime`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidades multilingues limitadas a la interpretacion de prompts: etiquetas en ingles y documentacion tambien en chino.
- No dispone de modo de vision ni modos de audio.

## Casos de uso

- Ilustracion de fan art: generar imagenes del personaje en poses y escenas concretas usando el prompt de disparo `lena_floria` junto con descripciones de vestuario, util porque el LoRA fija la identidad visual del personaje sin necesidad de prompts largos.
- Creacion de portadas para proyectos creativos derivados: el checkpoint E6 @ 1.0 produce resultados reproducibles a 832x1216 con Euler a, 24 pasos, CFG 6 y CLIP skip 2, configuracion ya validada por el autor.
- Prototipado de personajes en pipelines de difusion: integrar el LoRA en diffusers cargando el safetensors de `autism_pony/` sobre AutismMix Pony permite comprobar como interactua un adaptador de rank 64 con la base.
- Estudio comparativo de checkpoints de entrenamiento: los ficheros numerados E1-E6 y el no numerado (E7) permiten comparar el grado de sobreentrenamiento y la fidelidad al personaje entre epocas.
- Composicion de escenas con control de vestuario: al no existir token de ropa, el modelo es apropiado para experimentar con prompts descriptivos de prendas como el vestido blanco y dorado con colgante azul indicado en el ejemplo del autor.
- Recursos educativos sobre LoRA: sirve como caso practico de entrenamiento de LoRA de personaje con dataset pequeno (63 imagenes) y 315 pasos, y de por que los pesos de un linaje SDXL no son portables a otro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta cuatro imagenes de muestra de E6 @ 1.0 (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2) y aclara que no constituyen una matriz de evaluacion completa.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia estructural, el checkpoint LoRA pesa 456.527.916 bytes y el repositorio completo ocupa 3,2 GB, pero los requisitos de inferencia dependen del modelo base AutismMix Pony (familia SDXL), no del adaptador en si.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el autor no indica emplear GPUs de consumo concretas, aunque la resolucion de muestra (832x1216) y los pasos (24) son bajos.
- Opciones de despliegue: la libreria declarada es diffusers; el autor no documenta vLLM, llama.cpp, Ollama, TGI ni otros servidores, que en cualquier caso no aplican a un LoRA de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LenaFloria-Lora (este) | AutismMix Pony (SDXL) | LoRA rank 64 / alpha 32; 456.527.916 bytes por checkpoint E6 | no aplica | Sin benchmarks; 4 imagenes de muestra | creativeml-openrail-m | Hugging Face, 0 descargas, 0 likes |
| AutismMix Pony / AutismMix Confetti | SDXL | no disponible | no aplica | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Modelo base citado en la model card |
| Otros LoRA de personaje sobre Pony | SDXL | no disponible | no aplica | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | No se aportan referencias |

No se aportan datos de modelos comparables en la informacion proporcionada; la comparativa queda limitada al propio modelo y al linaje base que el autor cita.

## Limitaciones y advertencias

- Es un derivado hecho por fans y no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Los pesos solo son validos para el linaje AutismMix Pony. El autor prohibe explicitamente cargarlos sobre Illustrious o MOSS, y advierte de que esos ficheros llegaran mas tarde en la raiz y en `moss/`.
- El fichero sin numerar `autism_pony/lena_floria.safetensors` es E7 y no es la version recomendada; la recomendada es `lena_floria-000006.safetensors` (E6) a peso 1.0.
- Dataset de entrenamiento muy pequeno (63 imagenes), por lo que la generalizacion a poses, angulos y vestuarios fuera de la distribucion de entrenamiento es incierta.
- No hay token de ropa: si no se describe la prenda en el prompt, el modelo puede derivar a combinaciones no deseadas.
- En prompts de ojos cerrados debe omitirse el color de ojos para evitar conflictos en la leyenda.
- Licencia creativeml-openrail-m: impone condiciones de uso comercial y restricciones de redistribucion que deben revisarse antes de cualquier despliegue en produccion.
- Riesgo de alucinacion no aplica en el sentido de texto, pero si de artefactos visuales y deriva de identidad cuando el peso del LoRA se aleja de 1.0.
- Repositorio sin pipeline declarado, con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia externa de validacion por terceros.
- Las imagenes de muestra se generaron en AutismMix Confetti y no en AutismMix Pony, por lo que el aspecto final puede variar segun la base empleada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/LenaFloria-Lora
- Documentacion en chino del repositorio: ./README_zh.md (referenciada en la model card)
- Carpeta de pesos del linaje AutismMix Pony: `autism_pony/` dentro del repositorio
- Carpeta prevista para MOSS (todavia no poblada): `moss/`
- Carpeta de imagenes de muestra: `showcase_autism_pony/`
