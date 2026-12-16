# mlyang721/inkling2-gated-translator-lens

## Resumen

`inkling2-gated-translator-lens` es un conjunto de pesos de lentes de tokens (token lenses) para el modelo `thinkingmachines/Inkling-2-Mini`, publicado por el usuario mlyang721 como material de interpretabilidad. No es un modelo de lenguaje generativo: es una coleccion de matrices lineales, puertas (gates) y mapas de lectura entrenados para inspeccionar las activaciones internas de Inkling-2-Mini en distintas visitas (capas o iteraciones) y para traducir representaciones ocultas a distribuciones de tokens.

El repositorio se creo en el contexto del NDIF Looped Lens Challenge, una competicion de interpretabilidad centrada en modelos con arquitecturas en bucle (looped). Los ficheros `lens.safetensors` hasta `lens11.safetensors` corresponden a iteraciones de una entrega con gates y traductores lineales, mientras que la familia `general_u*.safetensors` contiene paquetes con un unico lens para todos los prompts, sin gate ni traductor.

Su relevancia es acotada: no sirve para desplegar aplicaciones de generacion de texto, sino para investigacion mecanistica sobre Inkling-2-Mini, analisis de representaciones intermedias y reproduccion de los resultados de las entregas del desafio. El repo ocupa 1,6 GB y se distribuye en formato safetensors bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; conjunto de lentes de tokens (gates, traductores lineales y mapas de lectura) para `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo objetivo Inkling-2-Mini) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,6 GB |
| Modelo objetivo | `thinkingmachines/Inkling-2-Mini` |
| Libreria | safetensors |
| Fecha de creacion | 2026-11-25 |
| Ultima actualizacion | 2026-12-02 |

## Arquitectura y entrenamiento

El repositorio no contiene un transformer ni un modelo generativo, sino artefactos de interpretabilidad asociados a un modelo en bucle. Segun la model card, los ficheros `lens*.safetensors` almacenan gates y traductores lineales que se aplican a las activaciones de Inkling-2-Mini en visitas concretas (por ejemplo, visitas 34, 38, 40, 44 a 46), y en versiones posteriores anaden mapas de lectura adicionales: mapas de coda, mapas de reinicio (restart maps), mapas de host, matrices de Jacobian lens y traductores para enunciados de dos saltos.

Las variantes `general_u*.safetensors` contienen paquetes con un unico lens aplicado a todos los prompts, sin gate ni traductor. Por ejemplo, `general_u6.safetensors` incluye cinco mapas de reinicio para las visitas 34, 36, 38, 39 y 40, entrenados sobre entre cinco y ocho familias de prompts; `general_u14.safetensors` amplia a ocho mapas (visitas 26, 28, 34, 36, 37, 38, 39 y 40). El codigo de uso (`lenses.py`, `main.py`) vive en la carpeta `submission/` de cada entrega del desafio, no en este repositorio, y cada entrega lee un fichero en un commit fijo, de modo que las subidas posteriores no alteran lo que se ejecuta.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO, ya que estos pesos no son un modelo entrenado con esos procedimientos sino mapas ajustados para tareas de lectura de activaciones.

## Capacidades

- Lectura de activaciones internas de Inkling-2-Mini mediante logit lens y variantes (looped lens, Patchscopes con mapas entrenados).
- Traduccion de representaciones ocultas a distribuciones de tokens en visitas especificas del modelo en bucle.
- Mapas de reinicio (restart maps) para visitas 26, 28, 34, 36, 37, 38, 39 y 40 en las variantes generales.
- Mapas de coda para visitas 44 a 46 en `lens3.safetensors` y posteriores.
- Matriz de Jacobian lens promediada en la visita 34 para enunciados de dos saltos (`lens10.safetensors`).
- Traductores para enunciados de dos saltos leidos en un token concreto (kind 6) en `lens7.safetensors`.
- Detector de erratas y tres traductores propios en la tercera version de la entrega con coda (fuera de este repositorio).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues propias: esas capacidades pertenecen al modelo objetivo Inkling-2-Mini, no a estos pesos.

## Casos de uso

- Investigacion mecanistica sobre Inkling-2-Mini: aplicar los mapas de reinicio de `general_u6.safetensors` o `general_u14.safetensors` para observar como evolucionan las representaciones en las visitas 34 a 40 y caracterizar el comportamiento del modelo en bucle.
- Reproduccion de entregas del NDIF Looped Lens Challenge: ejecutar la carpeta `submission/` de cada entrada contra el commit fijado del fichero correspondiente (`lens.safetensors`, `lens3.safetensors`, etc.) para verificar resultados publicados.
- Analisis de enunciados de dos saltos: usar los traductores de kind 6 de `lens7.safetensors` o la Jacobian lens de `lens10.safetensors` para estudiar como el modelo resuelve consultas de dos saltos en la visita 34.
- Deteccion de errores tipograficos en prompts: la tercera version de la entrega con coda incorpora un detector de erratas que lee `lens5.safetensors` junto con traductores propios del paquete de la entrega.
- Estudio de lectura de idioma: el mapa de la visita 37 en `general_u12.safetensors` esta ajustado para que el modelo nombre el idioma del texto que lee, util en analisis de representaciones linguisticas.
- Comparacion de estrategias de lectura (coda frente a reinicio frente a host): los ficheros `lens3` a `lens11` permiten contrastar readouts en visitas 44 a 46, reinicios en 34, 38 y 40, y lecturas de host en 34 y 35.
- Validacion de tecnicas Patchscopes: `lens11.safetensors` sustituye dos mapas de host por mapas ajustados para una pasada de un solo token, lo que permite comparar readouts de diez tokens frente a readouts de un token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,6 GB en safetensors, pero el consumo real depende del modelo objetivo Inkling-2-Mini y del codigo de la carpeta `submission/`, que no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo objetivo, no de estos pesos.
- Opciones de despliegue: no disponible. No es un modelo servible con vLLM, llama.cpp, Ollama ni TGI; se usa mediante el codigo de las entregas del desafio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros repositorios de lentes de tokens comparables para Inkling-2-Mini ni alternativas equivalentes del mismo desafio.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde prompts; es un conjunto de pesos de interpretabilidad.
- Los pesos estan acoplados a un modelo concreto (`thinkingmachines/Inkling-2-Mini`) y a visitas especificas; no son transferibles a otras arquitecturas.
- El codigo de uso (`lenses.py`, `main.py`) no esta en este repositorio, sino en la carpeta `submission/` de cada entrega; sin ese codigo los ficheros safetensors no son directamente utilizables.
- Cada entrega lee su fichero en un commit fijo, por lo que las subidas posteriores no afectan a ejecuciones ya registradas, pero si pueden confundir a quien reproduzca sin fijar el commit.
- Varios ficheros (`lens7`, `lens8`, `lens9`, `lens10`, `lens11`, `general_u3b`, `general_u3b5`, `general_u12`, `general_u14`) corresponden a versiones intermedias o no enviadas; su proposito experimental no esta validado fuera del desafio.
- La licencia MIT permite uso comercial de los pesos, pero no se especifican restricciones adicionales del modelo objetivo Inkling-2-Mini, que habria que consultar por separado.
- No hay informacion sobre sesgos, alucinacion, idiomas ni contexto porque estas propiedades pertenecen al modelo objetivo y no se documentan aqui.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlyang721/inkling2-gated-translator-lens
- Modelo objetivo: `thinkingmachines/Inkling-2-Mini` (referenciado en la model card; no se proporciona URL directa)
- NDIF Looped Lens Challenge: https://ndif-looped-lens-challenge.hf.space/
