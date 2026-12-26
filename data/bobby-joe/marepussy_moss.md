# Bobby-Joe/MarePussy_MOSS

## Resumen

MarePussy (version 0.69) es un adaptador LoRA publicado por el usuario Bobby-Joe sobre el modelo base OpenMOSS-Team/MOSS-Image-Base, un modelo de generacion de imagenes del ecosistema MOSS. El adaptador esta entrenado para generar representaciones realistas y estilizadas de genitales femeninos equinos, con un sistema de etiquetas textuales jerarquico que controla orientacion, coloracion, estado anatomico y tipo de pelaje.

El repositorio pesa 1,3 GB e incluye el archivo de pesos LoRA (`marepussy_moss-0.69e44.safetensors`, epoca 44) y dos flujos de trabajo para ComfyUI que requieren las extensiones `comfyui-impact-pack` y `comfyui-easy-use`. La model card documenta una sintaxis de prompt especifica y ejemplos por tipo de plano.

Es relevante unicamente dentro de comunidades de generacion de imagenes para adultos con modelos de difusion; no dispone de datos publicados sobre arquitectura del modelo base, benchmarks, licencia explicita ni idiomas soportados, y esta marcado con la etiqueta `not-for-all-audiences`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo de generacion de imagenes (base: OpenMOSS-Team/MOSS-Image-Base); arquitectura del modelo base no disponible |
| Parametros totales | no disponible (el repositorio ocupa 1,3 GB, incluidos pesos y flujos de trabajo) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (prompts en ingles segun los ejemplos de la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (`base_model_relation: adapter`) que se aplica sobre OpenMOSS-Team/MOSS-Image-Base. No se especifica en la informacion disponible el tipo de backbone (difusion, transformer de difusion u otro), el rango del LoRA, la tasa de aprendizaje ni el numero de pasos de entrenamiento. La unica referencia al entrenamiento es la version publicada: version 0.69, epoca 44, con el archivo `marepussy_moss-0.69e44.safetensors`.

La model card indica que, respecto a versiones anteriores, se ha reducido el desbordamiento de estilo fotorrealista ("style-bleed") para permitir imagenes mas estilizadas. El conjunto de datos cubre un vocabulario cerrado de atributos: orientacion vulvar (hacia abajo o hacia arriba), coloracion genital (oscura, palida o bitono), coloracion y estado de labios y clitoris (pursed/open, peeking/emerging/emerged), estado de la piel (seca o humeda) y diez colores de pelaje (bay, white, pinto, grey, black, chestnut, brown, reddish-brown, palomino, buckskin). No se documenta si hubo tecnicas de ajuste adicionales (RLHF, DPO u otras).

## Capacidades

- Generacion de imagenes mediante LoRA sobre un modelo de difusion MOSS-Image, orientada a contenido para adultos de tematica equina.
- Control fino mediante etiquetas en ingles con orden fijo: `marepussy [vulva_orientation][mp_colour][part][labia_state][clit_colour][clit_state][skin_state]`.
- Etiquetas de orientacion: `vulva facing down` / `vulva facing up`.
- Etiquetas de coloracion genital: `dark genitalia`, `pale genitalia`, `two-tone genitalia` (esta ultima solo para el estado `pursed`).
- Etiquetas por parte: `pale anus`, `dark anus`, `pale labia`, `dark labia`.
- Etiquetas de estado: `pursed labia`, `open labia`; `peeking clitoris`, `small clitoris`, `large clitoris`.
- Etiquetas de color de clitoris: `pale clitoris`, `dark clitoris`, `two-tone clitoris` (recomiendan `dark clitoris` en estados peeking/emerging por falta de datos).
- Etiquetas de piel: `dry skin`, `wet skin`.
- Etiquetas de pelaje (opcionales, en cualquier posicion): diez variantes de color.
- Control de encuadre mediante `close-up` y vistas angulares como `three-quarter view`.
- Integracion con ComfyUI mediante dos flujos JSON incluidos, con dependencias `comfyui-impact-pack` y `comfyui-easy-use`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio (es un modelo de generacion de imagenes).

## Casos de uso

- Generacion de imagenes ilustrativas para ficcion adulta de tematica equina: el adaptador responde a prompts compuestos por las etiquetas documentadas y permite fijar atributos anatomicos y de pelaje de forma reproducible.
- Creacion de contenido estilizado frente a fotorrealista: el autor indica que la version 0.69 reduce el style-bleed fotorrealista, por lo que es adecuada cuando se busca un acabado ilustrado.
- Produccion por lotes en ComfyUI: los flujos `0.69_config-node.json` y `0.69_workflow.json` automatizan el encadenado LoRA + sampler, util para generar variaciones sistematicas de prompts.
- Generacion de planos tecnicos por parte anatomica: con `close-up` y relaciones de aspecto (1:1 para ano o clitoris, 2:3 para labios, 9:16 para ano y labios juntos) se obtienen encuadres especificos sin anadir permisos de prompt adicionales.
- Estudio de control textural: el contraste `dry skin` / `wet skin` y los diez colores de pelaje permiten explorar variaciones de superficie y materia en un mismo personaje.
- Base para adaptadores derivados o experimentacion comunitaria: al ser un LoRA sobre un modelo base publico, otros autores pueden reutilizar la nomenclatura de etiquetas o tomar el adaptador como punto de partida para variantes.
- Documentacion de estilo en pipelines artisticos: el esquema de etiquetas ordenadas funciona como especificacion de prompt reutilizable en herramientas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se proporcionan requisitos de VRAM ni GPU recomendadas en la informacion disponible.
- El adaptador LoRA pesa parte del repositorio de 1,3 GB (junto con los flujos de trabajo ComfyUI); el consumo real dependera del modelo base MOSS-Image-Base, cuyos requisitos no estan documentados aqui.
- Dado que el despliegue documentado es en ComfyUI, se recomienda ejecutar sobre GPU con memoria suficiente para el modelo base; no hay datos concretos para fijar una cifra (no disponible).
- Opciones de despliegue: ComfyUI (flujos incluidos, con `comfyui-impact-pack` y `comfyui-easy-use`). No se documentan vLLM, llama.cpp, Ollama ni TGI (son para texto y no aplican al modelo base de imagenes).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables ni de parametros del propio modelo base, por lo que la comparativa no esta disponible. Como referencia estructural, cabria comparar con otros LoRA sobre MOSS-Image-Base, pero no se aporta informacion de licencias, contexto ni rendimiento de dichos adaptadores en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarePussy (Bobby-Joe/MarePussy_MOSS) | no disponible (LoRA sobre MOSS-Image-Base) | no disponible | no disponible | no disponible | Hugging Face, 3 likes y 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contenido exclusivamente para adultos (etiqueta `not-for-all-audiences`); no debe desplegarse en productos o servicios accesibles a menores ni en entornos publicos.
- Licencia no especificada: al no declararse de forma explicita, las condiciones de uso comercial y de redistribucion son inciertas. Habria que comprobar la licencia del modelo base OpenMOSS-Team/MOSS-Image-Base y ponerse en contacto con el autor antes de cualquier uso production.
- Limitacion conocida declarada por el autor: el clitoris solo muestra la orientacion correcta cuando la vulva mira hacia abajo (posicion de pie). Puede aparecer orientacion incorrecta en otros angulos.
- El conjunto de datos no contiene imagenes con `two-tone clitoris` en los estados peeking y emerging; el autor recomienda usar `dark clitoris` en esos casos.
- La etiqueta `two-tone genitalia` solo funciona con el estado `pursed`; fuera de ese contexto puede no aplicarse.
- La etiqueta `pale clitoris` combinada con genitales oscuros tendera a producir tonos grisaceos.
- La sintaxis de etiquetas cambio respecto a versiones anteriores (se eliminaron etiquetas unicas y se paso a una sintaxis mas verbosa), por lo que prompts antiguos no son directamente compatibles.
- Los ejemplos estan en ingles; no hay documentacion de rendimiento en otros idiomas.
- Sin datos de sesgos, alucinacion, evaluaciones cuantitativas ni pruebas de produccion; el adaptador tiene 3 likes y 0 descargas en el momento de la consulta, lo que indica una validacion comunitaria minima.
- Los flujos ComfyUI dependen de extensiones externas y pueden romperse con cambios de version de ComfyUI o de los nodos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bobby-Joe/MarePussy_MOSS
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Pesos LoRA: https://huggingface.co/Bobby-Joe/MarePussy_MOSS/blob/main/marepussy_moss-0.69e44.safetensors
- Flujo de configuracion (ComfyUI): https://huggingface.co/Bobby-Joe/MarePussy_MOSS/blob/main/workflows/0.69_config-node.json
- Flujo de generacion (ComfyUI): https://huggingface.co/Bobby-Joe/MarePussy_MOSS/blob/main/workflows/0.69_workflow.json
