# farc077/Emma_Canning_KREA2

## Resumen

Emma_Canning_KREA2 es un LoRA (adaptador de bajo rango) para generacion de imagenes a partir de texto, entrenado sobre el modelo base krea/Krea-2-Raw. Lo publica el usuario farc077 en Hugging Face y esta orientado a reproducir la apariencia de la actriz Emma Canning en escenas generadas. El adaptador ocupa aproximadamente 0,2 GB en el repositorio y se distribuye con la etiqueta ONESHOTLORA, lo que indica que fue generado de forma automatizada mediante la plataforma oneshotlora.com a partir de un conjunto reducido de imagenes de referencia.

El modelo resuelve un caso de uso muy concreto: la personalizacion de un modelo text-to-image para mantener la identidad de un rostro concreto en distintas poses, vestimentas y escenarios. Su relevancia es limitada fuera de ese nicho, ya que no es un modelo fundacional sino un adaptador ligero que requiere cargar el modelo base para funcionar. Se activa mediante una palabra gatillo especifica y se usa en flujos de generacion como ComfyUI, segun los ejemplos incluidos en la model card.

No se dispone de informacion sobre arquitectura interna, numero de parametros del adaptador, contexto o datos de entrenamiento mas alla de lo indicado en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base text-to-image |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la generacion es a partir de prompts de texto; no se especifican idiomas) |
| Licencia | other |
| Formato de pesos | no disponible (repositorio de 0,2 GB; no se detalla el formato de los ficheros) |

Datos adicionales: modelo base krea/Krea-2-Raw; pipeline text-to-image; palabra gatillo 3MM4C4N; generado con oneshotlora.com; creado el 2026-12-28 y actualizado el mismo dia.

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base krea/Krea-2-Raw para adaptar su comportamiento. No se publica informacion sobre el rango, las capas objetivo, la tasa de aprendizaje, el numero de pasos ni el tamano del dataset de imagenes utilizado. La etiqueta ONESHOTLORA y la referencia a oneshotlora.com indican un entrenamiento automatizado orientado a una identidad concreta, pero no hay detalles tecnicos verificables en la informacion disponible.

Tampoco se documenta si hubo tecnicas adicionales como regularizacion, data augmentation o ajuste de hiperparametros. La model card se limita a describir el modelo base y la palabra gatillo, e incluye tres ejemplos de prompt con imagenes de salida en una galeria (vestimenta formal en oficina, vestido rosa en un campo de hierba y camiseta blanca con vaqueros contra una pared).

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) heredada del modelo base krea/Krea-2-Raw.
- Personalizacion de identidad: reproduce la apariencia de la actriz Emma Canning al incluir la palabra gatillo 3MM4C4N en el prompt.
- Variacion de vestimenta, pose y escenario segun los ejemplos de la model card (ropa formal, vestido, ropa casual; interiores y exteriores).
- Control de encuadre y direccion de la mirada mediante lenguaje natural (por ejemplo, "looking at the camera").
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada.
- No se documenta soporte multilingue explicito; los ejemplos estan en ingles.

## Casos de uso

- Generacion de retratos de personaje consistentes: usar el LoRA con la palabra gatillo 3MM4C4N para producir variaciones de una misma identidad en distintas poses y vestuarios, util en previsualizacion de casting o conceptual art.
- Creacion de storyboards y moodboards: generar escenas con una identidad fija para ilustrar guiones o propuestas creativas antes de rodar o producir.
- Prototipado de vestuario: los ejemplos de la model card muestran cambios de ropa (camisa formal con blazer, vestido rosa con cardigan, camiseta con vaqueros), lo que permite explorar combinaciones rapidamente.
- Contenido editorial o de moda ficticio: generar imagenes de catalogo con una modelo consistente para maquetas de revista o presentaciones internas.
- Integracion en ComfyUI: los ejemplos incluidos usan nombres de fichero de ComfyUI (ComfyUI_temp_*), por lo que el flujo natural es cargar el LoRA sobre Krea-2-Raw dentro de un grafo de ComfyUI y ajustar prompts y semillas.
- Experimentacion en investigacion de personalizacion: servir como caso de estudio de LoRA de un solo disparo (one-shot) para comparar calidad de identidad frente a metodos con datasets mayores.
- Pruebas de consistencia de identidad: generar lotes con el mismo prompt y semillas distintas para evaluar cuanto se mantiene el rostro y que parametros afectan a la fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tres ejemplos cualitativos de prompt e imagen; no hay metricas objetivas como FID, CLIP score ni evaluaciones de similitud de identidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el adaptador; depende del modelo base krea/Krea-2-Raw, cuyos requisitos no se detallan en la informacion proporcionada.
- El LoRA en si ocupa aproximadamente 0,2 GB, por lo que el cuello de botella es el modelo base, no el adaptador.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: los ejemplos de la model card apuntan a ComfyUI con ficheros ComfyUI_temp_*. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a texto, no aplicables directamente a este adaptador text-to-image).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| farc077/Emma_Canning_KREA2 | LoRA sobre Krea-2-Raw, text-to-image | no disponible | no disponible | no disponible | other | Hugging Face (0 descargas, 0 likes) |
| krea/Krea-2-Raw | Modelo base text-to-image | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado como base_model) |
| Otros LoRA de identidad (genericos) | LoRA sobre modelos text-to-image | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos comparativos cuantitativos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se especifican los terminos exactos; es imprescindible revisar el fichero de licencia del repositorio y la licencia de krea/Krea-2-Raw antes de cualquier uso comercial.
- Uso de la imagen de una persona real: el modelo reproduce la apariencia de la actriz Emma Canning. El autor indica que el usuario es el unico responsable de cumplir la legislacion aplicable; debe valorarse el consentimiento, los derechos de imagen y la normativa local antes de publicar o comercializar imagenes generadas.
- Riesgo de alucinacion visual y artefactos: al ser un LoRA one-shot entrenado con un conjunto presumiblemente pequeno, la fidelidad de identidad puede degradarse en poses extremas, angulos poco frecuentes o rostros parcialmente ocultos.
- Sesgo de entrenamiento: no se documenta la composicion del dataset; es probable que el modelo herede sesgos del modelo base y de las imagenes de referencia.
- Idiomas: los ejemplos estan en ingles; no hay evidencia de buen funcionamiento con prompts en castellano.
- Sin benchmarks ni evaluaciones: no es posible verificar calidad frente a alternativas.
- Sin informacion de seguridad ni filtros: no se mencionan mecanismos de moderacion de contenido.
- Repositorio muy reciente (creado y actualizado el 2026-12-28) y sin descargas ni likes, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/farc077/Emma_Canning_KREA2
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Plataforma de generacion del LoRA: https://oneshotlora.com
