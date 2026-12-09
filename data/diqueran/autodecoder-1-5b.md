# diqueran/autodecoder-1.5b

## Resumen

`diqueran/autodecoder-1.5b` es un modelo publicado en Hugging Face por el usuario diqueran bajo licencia AGPL-3.0. Por el identificador se deduce que se trata de un modelo de aproximadamente 1.500 millones de parametros, presumiblemente orientado a generacion de texto, aunque la model card publicada no incluye ninguna descripcion funcional, arquitectonica ni de entrenamiento que lo confirme.

La informacion disponible es minima: el repositorio no tiene descargas ni interacciones, no declara pipeline ni idiomas soportados, y la model card se limita a la linea de licencia. Esto impide verificar la arquitectura, el volumen de datos de entrenamiento, el contexto maximo o las capacidades reales del modelo.

En la practica, este modelo debe tratarse como un artefacto sin documentar. Su relevancia actual es nula para produccion y su evaluacion requeriria inspeccionar directamente los pesos y la configuracion del repositorio, algo que queda fuera del alcance de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 1.500 millones (inferido del nombre, no confirmado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. La model card no especifica si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida o cualquier otra variante, ni incluye detalles sobre atencion, tokenizador o funcion de activacion.

Tampoco hay datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento, ni innovaciones tecnicas destacables. Toda la informacion de esta seccion debe considerarse no disponible.

## Capacidades

- No se documentan capacidades especificas en la model card.
- No hay confirmacion de generacion de texto, razonamiento, codigo o matematicas.
- No se indica soporte de tool calling ni function calling.
- No se indica soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues ni idiomas cubiertos.
- No se mencionan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Evaluacion exploratoria: cargar los pesos en un entorno aislado para inspeccionar la configuracion (`config.json`), el tokenizador y la arquitectura real antes de considerar cualquier uso.
- Experimentacion academica: utilizar el modelo como objeto de estudio para analizar decisiones de entrenamiento si se dispone de acceso a los ficheros del repositorio.
- Pruebas de robustez y seguridad: someterlo a baterias de prompts para medir alucinacion, sesgos y comportamiento en dominios sensibles, dado que no hay garantias documentadas.
- Fines de comparacion interna: incluirlo como linea base en experimentos propios de evaluacion, siempre que se documenten los resultados obtenidos.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, pipelines de CI/CD, analisis documental ni ninguna aplicacion con requisitos de calidad, trazabilidad o cumplimiento, al no existir informacion verificable sobre su comportamiento.
- Cualquier caso de uso comercial requiere antes una auditoria tecnica y legal completa por la licencia AGPL-3.0 y la ausencia de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de aproximadamente 1.500 millones de parametros, en FP16 se situaria en torno a 3 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, alrededor de 1,5-2 GB; en 4 bits, alrededor de 1 GB. Estas cifras son estimaciones genericas y no estan confirmadas para este modelo.
- GPU recomendadas: no disponible. Para un modelo de ese tamano bastaria una GPU consumer con 8 GB o mas de VRAM en cuantizacion, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente si, en tarjetas con 8-12 GB de VRAM y cuantizacion, pero no confirmado.
- Opciones de despliegue: no se especifican. Habria que verificar el formato de pesos del repositorio para determinar si es compatible con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de informacion suficiente sobre este modelo (arquitectura, contexto, rendimiento) para establecer una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no describe arquitectura, datos, capacidades ni limitaciones, lo que impide evaluar el modelo con criterios tecnicos.
- Riesgo elevado de alucinacion y comportamiento impredecible al no existir informacion sobre alineamiento o evaluaciones.
- Sesgos desconocidos: no hay informacion sobre la composicion del dataset ni sobre analisis de sesgo.
- Idiomas no declarados: no se puede garantizar soporte ni calidad en castellano ni en ningun otro idioma.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes; el uso en servicios en red puede requerir la publicacion del codigo fuente derivado. Es imprescindible revision legal antes de cualquier despliegue comercial.
- Sin descargas ni interacciones: no hay evidencia de uso por parte de la comunidad ni de validacion externa.
- No apto para produccion sin una auditoria tecnica completa de pesos, tokenizador y comportamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/diqueran/autodecoder-1.5b
- No se han encontrado papers, blogs, repositorios de codigo ni demos asociados en la informacion disponible.
