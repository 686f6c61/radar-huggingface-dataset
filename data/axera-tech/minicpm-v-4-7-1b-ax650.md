# AXERA-TECH/MiniCPM-V-4.7-1B-AX650

## Resumen

MiniCPM-V-4.7-1B-AX650 es una variante del modelo multimodal MiniCPM-V 4.7 en su version de 1B de parametros, publicada por AXERA-TECH y orientada a la plataforma AX650. Se trata de un paquete de pesos preparado para ejecutarse en el hardware de IA de borde (edge AI) de Axera, no de un modelo entrenado desde cero por este autor. La model card publicada es minima: unicamente declara la licencia Apache 2.0, sin descripcion de arquitectura, datos de entrenamiento ni instrucciones de uso.

Por la nomenclatura, el modelo pertenece a la familia MiniCPM-V, desarrollada por OpenBMB y el equipo de Tsinghua, especializada en modelos vision-language compactos pensados para despliegue en dispositivos con recursos limitados. La variante de 1B apunta a inferencia en NPUs de bajo consumo, lo que resulta relevante ahora porque permite llevar capacidades de comprension de imagen y texto a camaras, pasarelas IoT y equipos industriales sin depender de la nube.

La ficha se redacta con la informacion disponible; los datos tecnicos que el autor no ha publicado se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por nomenclatura, modelo vision-language de la familia MiniCPM-V) |
| Parametros totales | no disponible (la denominacion indica 1B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato orientado a la plataforma AX650) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no incluye informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Por el nombre y el ecosistema de origen, se trata previsiblemente de un modelo de la familia MiniCPM-V 4.7 adaptado por AXERA-TECH para la NPU AX650, con pesos convertidos o cuantizados para dicho acelerador.

No se dispone de detalles sobre innovaciones tecnicas del modelo base (por ejemplo, mecanismos de vision o compresion de tokens visuales) que puedan verificarse en la informacion proporcionada. Cualquier afirmacion al respecto deberia contrastarse con la documentacion oficial de MiniCPM-V y de AXERA-TECH.

## Capacidades

- Comprension de imagenes y texto: la nomenclatura V indica capacidad vision-language, aunque la model card no detalla tareas concretas.
- Generacion de texto en respuesta a entradas multimodales: inferido del tipo de modelo; no confirmado en la documentacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio, vision en video): no disponible.

## Casos de uso

- Inspeccion visual en el borde: despliegue en dispositivos con NPU AX650 para clasificar o describir imagenes de camaras industriales o de vigilancia en local, evitando enviar video a la nube.
- Pasarelas IoT con comprension de imagen: equipos de bajo consumo que reciben una foto y devuelven una descripcion textual o una etiqueta, aprovechando la variante de 1B.
- Asistentes embebidos en terminales: integracion en dispositivos con pantalla para responder preguntas sobre una imagen capturada por el usuario.
- Automatizacion de inventario y logistica: lectura de etiquetas o codigos visuales en dispositivos de mano con acelerador AX650.
- Sistemas de accesibilidad en local: descripcion de escenas o documentos para usuarios con discapacidad visual, ejecutada en hardware dedicado sin conexion.
- Prototipado de aplicaciones multimodales en entornos con restricciones de privacidad: procesamiento local de imagenes sensibles (documentos, rostros) sin salida a servidores externos.
- Evaluacion de la familia MiniCPM-V en NPUs de terceros: uso como referencia para desarrolladores que quieran medir prestaciones del modelo base sobre AX650.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de una variante para AX650, el despliegue previsto es sobre NPU dedicada, no sobre VRAM de GPU.
- GPU recomendadas: no disponible; el target declarado es la plataforma AX650 de Axera.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM-V-4.7-1B-AX650 | no disponible (1B por nombre) | no disponible | Apache 2.0 | Hugging Face (AXERA-TECH) |
| Modelos MiniCPM-V de OpenBMB | no disponible en esta ficha | no disponible | no disponible | Hugging Face (OpenBMB) |
| Otras variantes de MiniCPM-V para NPUs | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones verificadas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinacion ni evaluaciones de robustez del modelo.
- No se especifican idiomas soportados; el comportamiento multilingue es desconocido.
- No se indican la longitud de contexto ni las condiciones de cuantizacion, lo que impide estimar limites practicos de uso.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar las condiciones del modelo base MiniCPM-V y de las herramientas de conversion a AX650.
- Al ser un paquete orientado a hardware especifico (AX650), su portabilidad a otras plataformas no esta documentada y puede no ser directa.
- No hay informacion sobre proceso de entrenamiento, datos ni evaluaciones; no deberia asumirse comportamiento equivalente al modelo base sin verificacion previa.
- Descargas y likes nulos en el momento de la consulta sugieren un artefacto poco validado por la comunidad; conviene probar en entorno de staging antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/MiniCPM-V-4.7-1B-AX650
