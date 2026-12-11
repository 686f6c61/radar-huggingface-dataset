# introvoyz04/Facet-0

## Resumen

Facet-0 es un modelo fundacional robótico de tipo vision-language-action (VLA) desarrollado por Haoyuan Deng, Haichao Liu, Wenkai Guo y colaboradores, orientado a manipulación precisa con contacto físico intenso (contact-rich manipulation). El modelo combina un backbone vision-language PaliGemma con un experto de acciones basado en flow matching, y su innovación principal es que incorpora el estado cinemático y un historial causal de fuerzas y pares (wrench) exclusivamente en el experto de acciones, generando cada chunk de 50 pasos de acción junto con el wrench que se espera inducir.

El checkpoint publicado, `facet0-post-training`, es el resultado de un post-entrenamiento mediante refinamiento de política guiado por valor (value-guided policy refinement), durante el cual el backbone vision-language permanece congelado. El modelo recibe tres vistas de cámara (vista de tercera persona, vista de muñeca y una segunda vista de tercera persona), el estado del efector final, un historial de 10 wrenches y una instrucción en lenguaje natural, y produce acciones absolutas de pose del efector final más gripper.

Es relevante porque aborda un nicho poco cubierto por los VLA generalistas: tareas que requieren control fino de fuerza, como insertar un módulo de RAM hasta que encaje. El repositorio ocupa 6,2 GB y los pesos se distribuyen en formato Orbax checkpoint, con el backbone congelado almacenado en bfloat16. El modelo se publica bajo licencia Apache-2.0 y se apoya en el framework openpi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action: backbone PaliGemma (congelado) + experto de acciones con flow matching |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 para el backbone; checkpoint Orbax) |
| Idiomas soportados | no disponible (las instrucciones son en lenguaje natural; el modelo card no detalla idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Orbax checkpoint (`params/`), con `assets/norm_stats.json` y `config.json` |

## Arquitectura y entrenamiento

Facet-0 sigue un diseno de dos componentes: un backbone vision-language PaliGemma que procesa las tres vistas de imagen y la instruccion textual, y un experto de acciones que genera acciones mediante flow matching. La particularidad arquitectonica es la separacion de entradas: el estado cinematico (pose del efector final de 6 dimensiones, gripper de 1 dimension y wrench de 6 dimensiones, total 13) y el historial causal de 10 wrenches entran unicamente en el experto de acciones, no en el backbone. El experto produce simultaneamente un chunk de 50 acciones de 7 dimensiones (pose absoluta + gripper) y un wrench anticipado de 50x6 en newtons y newtons-metro; solo las acciones se ejecutan, mientras que el wrench es predictivo y se usa para registro.

El post-entrenamiento consiste en un refinamiento de politica guiado por valor, con el backbone vision-language congelado durante todo el proceso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El modelo se apoya en el codigo de openpi, que actua como framework de carga e inferencia, e incluye un parametro `guidance_scale` que interpola entre la rama incondicional (0.0) y la rama condicionada por etiqueta (1.0, valor por defecto).

## Capacidades

- Manipulacion robotica precisa con contacto: genera chunks de 50 acciones absolutas de pose del efector final mas gripper a partir de observaciones visuales y de estado.
- Prediccion de wrench: anticipa las fuerzas y pares que induciran las acciones, lo que permite monitorizar el contacto sin comandarlo directamente.
- Percepcion multivista: procesa vista de tercera persona, vista de muñeca y una segunda vista de tercera persona de forma conjunta.
- Condicionamiento por lenguaje natural: acepta instrucciones de subtarea en texto, como "press down the RAM until it locks into place".
- Historial causal de fuerzas: integra las ultimas 10 mediciones de wrench para razonar sobre la dinamica del contacto.
- Control guiado por `guidance_scale`: permite ajustar el equilibrio entre comportamiento incondicional y condicionado.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Ensamblaje de componentes electronicos: insertar modulos de RAM, conectores o tarjetas hasta que encajen, usando el historial de wrench para detectar el momento exacto de bloqueo y evitar forzar el componente.
- Insercion de precision en lineas de montaje: el modelo puede guiar un efector final hacia una ranura estrecha combinando la vista de muñeca con la prediccion de fuerzas esperadas, lo que resulta adecuado porque el experto de acciones razona sobre el contacto.
- Tareas de apriete controlado: atornillar o fijar elementos donde la prediccion de wrench permite anticipar el par necesario y detectar sobreapriete, registrando el wrench predicho para auditoria.
- Manipulacion deformable con contacto: manipular cables, juntas o materiales blandos donde la fuerza aplicada importa tanto como la posicion, gracias a la integracion del historial de 10 wrenches.
- Investigacion en VLA con contacto: servir como baseline reproducible para experimentos de manipulacion contact-rich, ya que el checkpoint es abierto (Apache-2.0) y se integra con openpi.
- Registro y analisis de politicas: usar la salida `wrench` como senal de diagnostico para comparar el comportamiento esperado frente al medido en el robot real, sin necesidad de comandarla.
- Prototipado en laboratorio con brazos colaborativos: desplegar el modelo en un banco de pruebas con camaras multiples y un efector final instrumentado con sensor de fuerza, aprovechando la interfaz de inferencia documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,2 GB, lo que da una cota inferior del espacio en disco necesario para los pesos; la VRAM depende del backbone PaliGemma y del experto de acciones, cuyos tamanos no se detallan.
- GPU recomendadas: no disponible. El checkpoint esta pensado para ejecutarse con el codigo de Facet-0 sobre openpi, que tipicamente requiere GPU; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada. Dado el tamano del repositorio (6,2 GB), es plausible que quepa en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: carga mediante el codigo de post-entrenamiento de Facet-0, construido sobre openpi (https://github.com/Physical-Intelligence/openpi). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo de robotica de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Facet-0 (facet0-post-training) | VLA con flow matching y prediccion de wrench | no disponible | no disponible | Apache-2.0 | Hugging Face (introvoyz04/Facet-0) |
| OpenPI (Physical Intelligence) | Framework y politicas VLA | no disponible | no disponible | Apache-2.0 | GitHub |
| PaliGemma | Vision-language | no disponible en esta ficha | no disponible | Gemma license | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a aspectos de licencia y disponibilidad.

## Limitaciones y advertencias

- No se han publicado datos de sesgos, y al ser un modelo de robotica el riesgo principal no es el sesgo textual sino el comportamiento fisico inesperado en entornos no representados en el entrenamiento.
- El modelo predice wrench pero no lo comanda; tratarlo como senal de control sin validacion podria provocar danos en el robot o en las piezas.
- No hay informacion sobre la distribucion de entrenamiento, por lo que se desconoce su robustez ante cambios de iluminacion, camaras, efectores o tareas fuera del dominio de manipulacion precisa.
- El soporte de idiomas no esta documentado; las instrucciones en lenguaje natural podrian funcionar peor fuera del idioma o dominio de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se apoya en PaliGemma, cuyos terminos de licencia deben verificarse por separado.
- El checkpoint requiere el codigo especifico de Facet-0 y openpi; no es un modelo de texto generico y no puede desplegarse con herramientas de inferencia LLM estandar.
- No se documentan garantias de seguridad ni protocolos de parada ante fallos de contacto.

## Enlaces

- Hugging Face: https://huggingface.co/introvoyz04/Facet-0
- Paper: https://arxiv.org/abs/2609.01596
- Repositorio base openpi: https://github.com/Physical-Intelligence/openpi
