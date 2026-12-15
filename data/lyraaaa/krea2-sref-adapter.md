# lyraaaa/krea2-sref-adapter

## Resumen

`lyraaaa/krea2-sref-adapter` es un adaptador de estilo para el modelo de generacion de imagenes Krea 2, desarrollado por lyraaaa y xkm. No es un modelo de lenguaje ni un generador de imagenes por si mismo: es un espacio latente de estilos que permite aplicar una estetica reproducible y controlable a cualquier generacion de Krea 2 sin modificar los pesos del modelo base. Cada estilo se identifica mediante un numero entero, de modo que el mismo codigo produce el mismo estilo con cualquier prompt y cualquier semilla.

Tecnicamente, el adaptador inyecta 108 tokens adicionales de 6.144 dimensiones cada uno en el saco de tokens de prompt que Krea 2 procesa junto a los parches de imagen. El repositorio ocupa 0,3 GB e incluye tres espacios de estilo (`sref_space.npz`, `sref_space_lg.npz` y `sref_space_variant.npz`), una funcion `style_block()` y utilidades para mezclar estilos mediante interpolacion de coordenadas. La licencia es MIT.

Su relevancia radica en que ofrece un mecanismo de control estilistico determinista, ligero y desacoplado del modelo base, util para pipelines de generacion de imagenes que necesitan consistencia visual entre llamadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de tokens de estilo sobre Krea 2 (bloque latente de 108 x 6144) |
| Parametros totales | No disponible (el adaptador no es un modelo neuronal; el repo pesa 0,3 GB) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (anade 108 tokens al prompt de Krea 2) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | NPZ (`sref_space.npz`, `sref_space_lg.npz`, `sref_space_variant.npz`) y codigo Python |

## Arquitectura y entrenamiento

Krea 2 procesa el prompt en dos etapas: un codificador de texto Qwen3-VL genera estados ocultos y una etapa interna llamada text fusion (seguida de un MLP) los convierte en una fila de tokens de prompt de 6.144 dimensiones. Esos tokens se colocan delante de los parches de imagen y los 28 bloques del modelo los procesan conjuntamente durante el denoising. Los tokens de prompt no llevan posicion, por lo que pueden anadirse tokens extra al saco sin romper el esquema.

El adaptador convierte un numero entero en un bloque de estilo de 108 x 6.144 mediante tres pasos: (1) inyeccion de ruido, donde el codigo actua como semilla de un generador que extrae 64 valores de una curva normal escalados por un vector `sd` de 64 componentes; (2) proyeccion, donde una matriz fija `basis` de forma [64, 108, 6144] combina linealmente esas 64 coordenadas; y (3) ponderacion por un escalar `strength`. El bloque resultante se concatena tras el text fusion y su MLP, con posicion cero igual que los tokens de prompt, en cada paso de denoising. No se modifica ningun peso del modelo base.

No se dispone de informacion sobre el proceso de entrenamiento del adaptador (datos, numero de tokens, si hubo ajuste fino o derivacion estadistica del espacio latente). El material disponible describe unicamente la inferencia y el uso.

## Capacidades

- Aplicacion de estilos reproducibles a generaciones de Krea 2 mediante un codigo entero.
- Determinismo: el mismo codigo produce el mismo estilo con cualquier prompt y cualquier semilla.
- Mezcla de estilos mediante interpolacion de coordenadas en el espacio de 64 dimensiones.
- Ajuste de intensidad del estilo con el parametro `strength` (valores de referencia: 6 para restyle completo, 3 para ligero, 0 desactivado, por encima de 10 domina al prompt).
- Tres espacios de estilo alternativos (`default`, `lg`, `variant`) con resultados ligeramente distintos para el mismo codigo.
- Compatibilidad con classifier-free guidance: el bloque se anade en la pasada condicional.
- Paso opcional de "loosen" en el sampler para sesgar la atencion sobre los tokens de prompt durante los tres primeros pasos de denoising.
- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento, y no soporta tool calling ni agentes.

## Casos de uso

- Generacion de imagenes con identidad visual consistente: en un pipeline de creacion de contenido, fijar un codigo de estilo permite que todas las imagenes de una campana compartan la misma estetica sin depender de la semilla ni del prompt.
- Prototipado rapido de direcciones artisticas: explorar 64 codigos en una hoja de contacto (como los ejemplos del repositorio) para seleccionar estilos antes de producir assets finales.
- Control de estilo en produccion sin reentrenar: al no modificar los pesos de Krea 2, se puede anadir el adaptador a un pipeline existente concatenando un bloque de 108 tokens en cada paso de denoising.
- Mezcla de estilos para briefs intermedios: promediar las coordenadas de dos codigos para obtener una estetica hibrida, util cuando el cliente pide una combinacion de dos referencias.
- Consistencia de personaje y fondo en series: en prompts de retrato, algunos codigos reestilizan mas el fondo que el sujeto, lo que permite mantener al personaje estable mientras se varia el entorno.
- Ajuste fino de intensidad por formato: el mismo codigo puede requerir distinto `strength` segun el tamano de imagen, lo que permite calibrar el efecto en distintos formatos de salida.
- Integracion en herramientas de diseno: el codigo Python `style_block()` se integra en pipelines de difusion personalizados para exponer un selector numerico de estilos en una interfaz de usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; el adaptador anade 108 tokens al contexto de Krea 2, con un impacto marginal frente a los requisitos del modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada; dependen del modelo Krea 2 sobre el que se aplica.
- Cabe en consumer GPU: no disponible; depende de Krea 2.
- Opciones de despliegue: integracion en pipelines de difusion de Krea 2 mediante Python (el repositorio incluye `sref.py` y un Space interactivo en Hugging Face). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de adaptador.
- Latencia y throughput estimados: no disponibles; el coste adicional es la concatenacion de 108 tokens en cada paso de denoising.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores de estilo comparables para Krea 2 ni alternativas equivalentes en la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Krea 2 y su pipeline de difusion para funcionar.
- Algunos codigos arrastran un objeto recurrente junto con el estilo, lo que puede no ser deseable en todos los prompts.
- En prompts de retrato, algunos codigos reestilizan mas el fondo que el sujeto.
- El mismo codigo puede necesitar distinto `strength` segun el tamano de imagen.
- Valores de `strength` por encima de 10 pueden dominar al prompt y anular detalles solicitados.
- El paso opcional de "loosen" con valores altos puede hacer que se pierdan detalles del prompt.
- El repositorio no documenta el entrenamiento ni la composicion del espacio latente, por lo que no se puede auditar el origen de los estilos.
- Licencia MIT: permite uso comercial, pero no se especifican restricciones adicionales sobre el modelo base Krea 2, que debe consultarse por separado.
- No se dispone de informacion sobre sesgos, idiomas ni riesgos de alucinacion, ya que el adaptador no genera texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lyraaaa/krea2-sref-adapter
- Codigo fuente: https://github.com/lyramakesmusic/krea2-sref-adapter
- Demo interactiva (Space): https://huggingface.co/spaces/lyraaaa/krea2-sref-adapter
- Autor lyraaaa en X: https://x.com/_lyraaaa_
- Coautor xkm en X: https://x.com/kxm43
