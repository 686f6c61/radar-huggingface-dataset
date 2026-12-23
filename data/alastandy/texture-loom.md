# alastandy/Texture-Loom

## Resumen

Texture-Loom es un repositorio de modelos de generacion de mapas PBR (physically based rendering) publicado por el usuario alastandy bajo el sello Loom Factory. No es un modelo de lenguaje: agrupa 38 modelos especializados que predicen mapas de profundidad, rugosidad y normales para distintas categorias de materiales (corteza, ladrillo, hormigon, tela, cuero, metal, papel, roca, particulas, etc.).

La libreria declarada es `coreml` con pesos tambien en `safetensors`, y el repositorio ocupa 1,7 GB. El flujo de consumo previsto es que el cliente descargue un `manifest.json` y baje solo los modelos que necesite, lo que sugiere un uso en aplicaciones de creacion de materiales 3D y pipelines de renderizado en macOS/iOS.

Las arquitecturas declaradas en la model card son `loom-factory-material-compact-naf-v1`, `loom-factory-material-compact-naf-v2`, `loom-factory-material-compact-naf-v2.1` y `loom-factory-material-pyramid-v2`. No hay informacion publicada sobre parametros, contexto, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `loom-factory-material-compact-naf-v1` / `-v2` / `-v2.1` y `loom-factory-material-pyramid-v2` (NAF: red de campos de atencion; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo de vision/mapas) |
| Tipos de cuantizacion | no disponible (pesos CoreML y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | CoreML y safetensors |
| Tamano del repositorio | 1,7 GB (38 modelos) |
| Categorias de material | 13 (Bark, Bricks, Cement Concrete Pavement, Drywall, Fabric, Ground, Leather, Medium Particles, Metal, Paper, Rock Cliff Marble, Small Particles y otras) |
| Mapas por material | 3 (depth, roughness, normal) |

## Arquitectura y entrenamiento

La model card identifica dos familias de arquitectura: `loom-factory-material-compact-naf-v1` (mayoritaria, usada en practicamente todos los mapas depth y roughness) y variantes `naf-v2` / `naf-v2.1`, junto con una `loom-factory-material-pyramid-v2` empleada en el mapa normal de Bark. El prefijo "naf" sugiere redes con campos de atencion (Neural Attention Fields), aunque la model card no detalla la topologia, el numero de capas ni la resolucion de entrada/salida.

No se publica informacion sobre el dataset de entrenamiento, el numero de imagenes, el proceso de generacion de etiquetas ni si hubo etapas de refinamiento o ajuste fino. Tampoco se documentan innovaciones tecnicas concretas mas alla de la nomenclatura de arquitectura y la existencia de un `manifest.json` para seleccion de modelos.

## Capacidades

- Prediccion de mapas de profundidad (depth) a partir de texturas de material.
- Prediccion de mapas de rugosidad (roughness) para materiales PBR.
- Prediccion de mapas de normales (normal) para materiales PBR.
- Cobertura de 13 categorias de material: corteza, ladrillo, hormigon de pavimento, pladur, tela, terreno, cuero, particulas medianas, metal, papel, roca de marmol y particulas pequenas, entre otras.
- Ejecucion en el ecosistema CoreML (macOS/iOS) y carga de pesos en safetensors.
- Seleccion por manifiesto: el cliente descarga solo los modelos necesarios.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes, capacidades multilingues ni modo de pensamiento.

## Casos de uso

- Creacion de materiales PBR en motores 3D: dado un mapa de color base de un material (por ejemplo, ladrillo), ejecutar los tres modelos de la categoria (depth, roughness, normal) para completar el set de texturas y alimentar un shader PBR en Unity, Unreal o Blender.
- Pipelines de renderizado en macOS/iOS: al estar empaquetado en CoreML, los modelos pueden integrarse en una app nativa que genere mapas PBR en el dispositivo sin depender de servicios en la nube.
- Prototipado rapido de assets para videojuegos: generar mapas de normales y rugosidad a partir de texturas de referencia para reducir el trabajo manual de esculpido y bakeado en fases tempranas.
- Automatizacion de bibliotecas de materiales: un script que recorra un catalogo de texturas, consulte `manifest.json` y aplique el modelo correspondiente a cada categoria para poblar una biblioteca PBR de forma masiva.
- Herramientas de fotogrametria y escaneo: completar mapas de profundidad y normales a partir de texturas capturadas de superficies reales (corteza, roca, hormigon) para reconstruccion 3D.
- Efectos visuales y simulacion: generar mapas de rugosidad y normales para materiales de particulas (Small Particles, Medium Particles) en simulaciones de fluidos o polvo.
- Editor de materiales en tiempo real: integracion en un editor que permita al artista subir una textura y obtener el set PBR completo en segundos, usando el manifiesto para cargar solo los modelos de la categoria seleccionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio completo ocupa 1,7 GB, pero cada modelo individual es mucho menor; no se documenta el tamano por modelo ni la memoria de inferencia.
- GPU recomendadas: no disponible. Al estar en CoreML, el despliegue natural es en Apple Silicon (M1/M2/M3/M4) con Neural Engine o GPU integrada.
- Compatibilidad con GPU consumer: no confirmada. Los pesos CoreML estan orientados a hardware Apple; la disponibilidad de los safetensors para CUDA no esta documentada.
- Opciones de despliegue: CoreML (macOS/iOS) como via principal; carga de safetensors mediante frameworks de Python no especificados. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de parametros que permitan una comparativa cuantitativa con alternativas como Material Maker, Substance Sampler o modelos de prediccion de normales tipo MiDaS/Depth Anything. La comparativa se limita a caracteristicas estructurales:

| Modelo | Tipo | Cobertura | Formato | Licencia |
|---|---|---|---|---|
| Texture-Loom | 38 modelos PBR por material | 13 categorias, 3 mapas | CoreML, safetensors | no disponible |
| Substance Sampler (Adobe) | Herramienta comercial | Generacion PBR general | Propietario | Comercial |
| Material Maker | Herramienta procedural | Generacion PBR general | Propietario/abierto | GPL/MIT segun componente |
| Depth Anything / MiDaS | Modelo de profundidad | Depth generico | PyTorch | MIT/Apache (segun version) |

## Limitaciones y advertencias

- La licencia no esta declarada: no se puede asumir uso comercial sin consultar al autor.
- No hay informacion sobre sesgos, dominios de entrenamiento ni calidad de los mapas generados.
- La cobertura se limita a 13 categorias de material; texturas fuera de esas categorias no tienen modelo asociado.
- El empaquetado CoreML restringe el despliegue fuera del ecosistema Apple; los safetensors incluidos no garantizan compatibilidad directa con frameworks CUDA.
- Varios enlaces de la model card aparecen truncados (por ejemplo, `checkpoi` en lugar de un identificador completo), lo que puede dificultar la localizacion de modelos concretos.
- No se documenta resolucion de entrada/salida, precision numerica ni requisitos de memoria, lo que complica la planificacion en produccion.
- Riesgo de alucinacion no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de mapas PBR inconsistentes sin validacion visual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alastandy/Texture-Loom
- Manifiesto de modelos: https://huggingface.co/alastandy/Texture-Loom/blob/main/manifest.json
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
