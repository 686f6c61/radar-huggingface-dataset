# colinurbs/moss-trains-lora

## Resumen

MOSS-Image LoRA "North American Diesel Freight Trains v1.1" es un adaptador de bajo rango (LoRA) desarrollado por el usuario colinurbs para el modelo de difusion de imagenes OpenMOSS/MOSS-Image-Base. Su proposito es especializar el generador en fotografia ferroviaria de la era diesel norteamericana, replicando el estilo de las fotos de aficionados al ferrocarril (railfans). No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de aproximadamente 1,2 GB de repositorio que se aplica sobre el modelo base para inyectar conocimiento visual de locomotoras y material rodante.

El adaptador se entreno sobre 4.988 fotografias de Wikimedia Commons con licencias CC BY, BY-SA, CC0, dominio publico y GFDL, organizadas en 46 clases: 33 modelos de locomotora (desde la EMD F7 hasta la SD70ACe, pasando por GE U23B, ET44AC, ALCO RS-3 y MLW RS-18) y 13 tipos de material rodante (boxcar, covered hopper, tank car, well car, caboose, entre otros), cubriendo companias de Clase I, regionales y fallen flags. La version 1.1 anade una segunda pasada de entrenamiento sobre la 1.0 con calentamiento y decaimiento coseno, mejorando nitidez y fidelidad de modelos y esquemas de pintura.

Es relevante para quienes necesitan generar imagenes consistentes de ferrocarril norteamericano sin reentrenar un modelo completo: el LoRA se aplica en inferencia con fuerza 1.0 y CFG 3, y funciona tanto sobre MOSS-Image-Base como sobre MOSS-Image-SFT (esta ultima con mas nitidez y mejor rotulacion, aunque con aspecto mas brillante). El modelo no dispone de pipeline declarado, licencia ni idiomas especificados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion MOSS-Image-Base |
| Parametros totales | no disponible (rango LoRA 64, alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible para el LoRA; el entrenamiento se realizo en INT8 |
| Idiomas soportados | no disponible (prompts en ingles segun ejemplos de la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`na_diesel_freight_moss_v1.1.safetensors`, `trains_v1-000001.safetensors`) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA con rango 64 y alpha 16, aplicada sobre el modelo de difusion OpenMOSS/MOSS-Image-Base. El entrenamiento se realizo con kohya sd-scripts (variante para MOSS-Image) sobre una GPU RTX 4070 Super en precision INT8 con block swap, optimizador AdamW8bit, batch 1 y buckets de 1 megapixel. Cada fotografia se acompano de una unica caption larga en el formato nativo de MOSS.

El dataset consta de 4.988 imagenes de Wikimedia Commons distribuidas en 46 clases. La version 1.0 se entreno con tasa de aprendizaje 1e-4 constante durante una pasada (4.988 pasos). La version 1.1 realizo una segunda pasada de 4.988 pasos sobre la 1.0, con calentamiento de 200 pasos hasta 1e-4 y decaimiento coseno hasta el 10% de esa tasa. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al tratarse de un modelo generativo de imagenes.

## Capacidades

- Generacion de imagenes fotorrealistas de trenes de mercancias diesel norteamericanos en estilo de fotografia de aficionado.
- Reproduccion de 33 modelos de locomotora concretos (EMD F7 a SD70ACe, GE U23B a ET44AC, ALCO RS-3, MLW RS-18) y 13 tipos de material rodante.
- Representacion de esquemas de pintura y colores de companias ferroviarias (Union Pacific, Southern Pacific, etc.).
- Rotulacion de numeros de carretera cortos de forma fiable; letras largas y escudos (heralds) pueden aparecer distorsionados.
- Control mediante prompts descriptivos en formato de pie de foto de railfan, sin palabra de activacion (trigger word).
- Compatible con MOSS-Image-Base y MOSS-Image-SFT; en la variante SFT produce imagenes mas nitidas y mejor rotulacion, a costa de un aspecto mas brillante.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto; es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion editorial y articulos de divulgacion ferroviaria: generar imagenes de locomotoras concretas (por ejemplo, una Southern Pacific SD45 en Tehachapi) para acompanar reportajes, gracias al conocimiento de modelos y esquemas de pintura inyectado por el LoRA.
- Creacion de material para aficionados y modelismo: producir referencias visuales de material rodante y libreas para maquetas o publicaciones de nicho, con prompts que especifican constructor, modelo y colores.
- Prototipado de conceptos artisticos: explorar composiciones de paisaje ferroviario (curvas, praderas, montanas) con encuadres de tres cuartos frontales tipicos de la fotografia de railfan.
- Generacion de assets para simuladores o juegos: obtener texturas e imagenes de referencia de trenes diesel norteamericanos para documentacion o pantallas de carga.
- Contenido para redes y comunidades ferroviarias: crear imagenes ilustrativas de compañias y epocas concretas (Clase I, regionales, fallen flags) sin necesidad de sesiones fotograficas.
- Educacion y documentacion tecnica: ilustrar diferencias visuales entre modelos de locomotora (F7 frente a SD70ACe, por ejemplo) en materiales didacticos, asumiendo las limitaciones de fidelidad en rotulacion larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 1,2 GB en el repositorio, por lo que su carga adicional en VRAM es reducida frente al modelo base.
- El entrenamiento se realizo en una RTX 4070 Super (12 GB de VRAM) en INT8 con block swap, lo que indica que el flujo de entrenamiento cabe en GPU de consumo.
- Para inferencia se requiere ademas cargar MOSS-Image-Base o MOSS-Image-SFT; la VRAM total dependera de la precision y del modelo base, dato no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible de forma explicita; el autor valida una RTX 4070 Super para entrenamiento. Para inferencia se puede asumir que tarjetas consumer de gama alta son suficientes, si bien no se aportan cifras.
- Opciones de despliegue: no se especifican; el ecosistema habitual seria el runtime de difusion compatible con MOSS-Image y carga de LoRA en safetensors.
- Latencia y throughput: no disponibles. La model card indica 30 pasos para la muestra de entrenamiento y 50 pasos con CFG 3 para uso recomendado.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto/tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| colinurbs/moss-trains-lora (v1.1) | LoRA de imagen | OpenMOSS/MOSS-Image-Base | Repo 1,2 GB; rango 64 | no disponible | Hugging Face y Civitai |
| colinurbs/moss-passenger-trains-lora | LoRA de imagen | OpenMOSS/MOSS-Image-Base | no disponible | no disponible | Hugging Face |
| Modelos LoRA ferroviarios de la comunidad | LoRA de imagen | Distintos modelos de difusion | no disponible | no disponible | Civitai y otros repositorios |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los escudos ferroviarios (heralds) y las rotulaciones largas aparecen a veces distorsionados; solo los numeros de carretera cortos son fiables.
- Modelos visualmente parecidos pueden mezclarse (por ejemplo, SW1500 y RS-18).
- Los coil cars funcionan de forma irregular sobre MOSS-Image-Base.
- Quedan fuera de alcance la traccion vapor, los trenes de pasajeros y el material no norteamericano.
- La licencia no esta declarada en la ficha de Hugging Face, por lo que el uso comercial no puede confirmarse; conviene contactar con el autor antes de produccion.
- El dataset proviene de Wikimedia Commons con licencias CC BY, BY-SA, CC0, dominio publico y GFDL; las imagenes generadas pueden heredar sesgos de composicion y de las fotografias originales.
- No se especifican idiomas soportados; los ejemplos de prompt estan en ingles.
- Riesgo de alucinacion visual: el modelo puede inventar detalles de libreas o numeros no presentes en el entrenamiento.
- La version 1.0 es mas blanda a fuerza 1.0; se recomienda usar la 1.1.

## Enlaces

- Hugging Face: https://huggingface.co/colinurbs/moss-trains-lora
- Civitai: https://civitai.com/models/3012134
- LoRA complementario de trenes de pasajeros: https://huggingface.co/colinurbs/moss-passenger-trains-lora
- Modelo base: https://huggingface.co/OpenMOSS/MOSS-Image-Base
- Modelo base alternativo (SFT): https://huggingface.co/OpenMOSS/MOSS-Image-SFT
