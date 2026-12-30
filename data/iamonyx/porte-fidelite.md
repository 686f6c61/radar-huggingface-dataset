# iamonyx/porte-fidelite

## Resumen

`iamonyx/porte-fidelite` no es un modelo de lenguajes, sino un kit de herramientas de control de calidad que el estudio iamonyx publica en Hugging Face bajo sus colecciones de modelos. Contiene dos programas independientes para verificar que las imagenes y las voces generadas de su personaje Onyx (modelado en Blender y animado en Unreal Engine 5) se ajustan a los estandares oficiales del personaje antes de publicarse.

La puerta de imagenes (`qa-gate/`) aplica tres comprobaciones deterministas locales: distancia de color CIEDE2000 frente a la paleta de la guia de estilo, una heuristica de proporciones cabeza-silueta y un prefiltro de similitud coseno mediante DINOv3 ViT-S/16 en ONNX sobre CPU. La puerta de voz (`verificateur-voix/`) calcula la frecuencia fundamental mediana de una grabacion y la compara con la banda de referencia de la voz master (123-151 Hz, referencia 137 Hz).

Su relevancia radica en que ofrece un patrocinio automatico y sin dependencias externas para los pipelines generativos (Blender, Unreal, ComfyUI), reduciendo la revision manual de decenas de imagenes generadas. El repositorio no incluye pesos de ningun modelo de lenguaje ni de personaje: exclusivamente codigo y umbrales de calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta de QA; incluye DINOv3 ViT-S/16 en ONNX para el prefiltro de similitud) |
| Parametros totales | No disponible (solo se usa el modelo DINOv3 ViT-S/16 como prefiltro) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Frances (README y codigo); la imagen y el audio no son dependientes del idioma |
| Licencia | MIT para el codigo; el personaje Onyx y su referencia canonica no se distribuyen y siguen siendo propiedad del estudio |
| Formato de pesos | No aplica; DINOv3 ONNX se descarga desde `onnx-community/dinov3-vits16-pretrain-lvd1689m-ONNX` |

## Arquitectura y entrenamiento

Se trata de un paquete de scripts de Python, no de un modelo entrenado. La puerta de imagenes `qa-gate/qa_gate.py` ejecuta tres pasos secuenciales: (1) calculo de la paleta dominante de la imagen en espacio CIELAB D65 y comparacion frente a la paleta oficial mediante delta E CIEDE2000, con PASS si el delta E mediano <= 6,5 y la cobertura conforme >= 85 %; (2) estimacion heuristica de proporciones (anchura de cabeza / altura de silueta) contrastada contra los encuadres canonicos (busto ~0,70; cuerpo entero ~0,47); (3) prefiltro de similitud por coseno con DINOv3 ViT-S/16 ejecutado localmente en CPU mediante ONNX. El resultado se emite en texto y en un JSON completo con codigos de salida 0 (todo PASS), 1 (al menos un A SURVEILLER) y 2 (al menos un REJET).

No hay datos de entrenamiento asociados. Los umbrales de calibracion y las pruebas negativas estan documentados en `qa-gate/README.md`: por ejemplo, un desplazamiento de hue de +18 grados reduce la cobertura al 7 % y produce REJET. La puerta de voz `verificateur-voix/verifier-voix.py` calcula la frecuencia fundamental mediana y verifica que caiga en 123-151 Hz (valor de referencia 137 Hz).

## Capacidades

- Verificacion automatica de fidelidad de imagenes generadas frente a una referencia canonica local.
- Comprobacion cuantitativa de paleta en espacio CIELAB con delta E CIEDE2000 y cobertura por hue.
- Heuristica de proporciones para distinguir encuadres (busto vs. cuerpo entero).
- Prefiltro de similitud visual basado en DINOv3 ViT-S/16 en ONNX sobre CPU.
- Emision de veredictos legibles (PASS / A SURVEILLER / REJET) y JSON estructurado.
- Control de voz mediante medida de pitch (f0 mediano) sobre grabaciones WAV.
- Integracion en scripts por codigos de salida (0, 1, 2) y opcion `--ref` para referencia propia.
- Funcionamiento 100 % local tras instalar dependencias; sin servicios externos.

## Casos de uso

- Curaduria de lotes generativos en ComfyUI: tras generar 50 imagenes de Onyx, ejecutar `qa-gate` sobre el directorio y revisar solo las que pasan el filtro, reduciendo la revision manual a las candidatas validas.
- Integracion en pipelines de CI/CD de un estudio de videojuego: el script devuelve codigos de salida (0/1/2), permitiendo bloquear automaticamente el despliegue de material con REJET.
- Control de coherencia de assets en modelado 3D: ejecutar la puerta 3D del repositorio hermano `gabarits-porte-3d` con los mismos umbrales proporcionales (<= 3 % en proporciones, <= 2 % en rasgos) para modelos exportados desde Blender.
- Bambalina de animacion: antes de subir una toma a Unreal Engine 5, la puerta de voz descarta grabaciones con f0 fuera de la banda de 123-151 Hz.
- Auditoria de material recepcionado de colaboradores externos: el JSON estructurado sirve como informe de conformidad firmado por cada asset.
- Sistemas de generacion supervisada: usar el `qa-gate` como recompensa binaria en un bucle de filtrado de imagenes sinteticas hasta que alcancen PASS.
- Verificacion de color y proporciones en renders exportados de Unreal: la paleta de referencia funge de guia de estilo mecanizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor cita unicamente una prueba negativa cualitativa: un desplazamiento de hue de +18 grados hace caer la cobertura al 7 %, resultando en REJET.

## Requisitos de hardware

- Inferencia con DINOv3 ViT-S/16 en ONNX sobre CPU: no requiere GPU; un modelo ViT-S/16 (aproximadamente 21M de parametros) ronda una fraccion de segundo por imagen en CPU moderna.
- GPU recomendadas: no aplica, el diseno es deliberadamente local y sobre CPU.
- Cabe en cualquier equipo de desarrollo; incluso un portatil sin GPU puede ejecutar `qa-gate`.
- Despliegue: ejecucion directa por linea de comandos via un entorno virtual Python (`python3 -m venv .venv`); no se mencionan contenedores, vLLM, llama.cpp u otros.
- Latencia y throughput no publicados; por la naturaleza determinista y el tamano del modelo ONNX, apto para lotes de decenas de imagenes por minutos.
- La puerta de voz requiere unicamente Python y el fichero WAV; no especifica dependencias GPU.

## Comparativa con modelos similares

No se dispone de comparativa directa porque `porte-fidelite` no es un modelo de lenguajes con competidores en la misma categoria, sino una herramienta de QA especifica del personaje Onyx.

| Herramienta | Tipo | Comprobaciones | Licencia | Distribucion |
|---|---|---|---|---|
| `iamonyx/porte-fidelite` | QA de imagen y voz | Paleta CIEDE2000, proporciones, coseno DINOv3, pitch | MIT | Publico en HF |
| `iamonyx/gabarits-porte-3d` | QA 3D | Proporciones <= 3 %, rasgos <= 2 %, colores de guia | No disponible | Repositorio hermano comentado en la model card |
| DINOv3 ViT-S/16 (usado como prefiltro) | Vision general | Similitud semantica | No disponible en la ficha | Descargable via ONNX Community |

## Limitaciones y advertencias

- No distribuye la referencia canonica del personaje Onyx: el usuario debe aportar su propio archivo con `--ref`; sin el, la comparacion de paleta y similitud no tiene fuerza.
- El prefiltro DINOv3 ViT-S/16 es un filtro aproximado: no sustituye la decision humana; la propia model card indica que "l'humain tranche au final".
- Los umbrales de delta E (<= 6,5), cobertura (>= 85 %) y proporciones (busto 0,70 / cuerpo entero 0,47) estan calibrados para Onyx; no son transferibles sin recalibrar a otros personajes.
- La heuristica de proporciones basa el veredicto en el recorte de la imagen; encuadres no canonicos pueden provocar falsos positivos.
- La puerta de voz solo verifica f0 mediano; no detecta cambios de timbre, prosodia ni problematicas de calidad de audio.
- No se proporciona soporte para otros idiomas en la documentacion ni interfaz traducida; solo frances.
- El personaje Onyx y su referencia canonica siguen siendo propiedad del estudio, no cubiertos por la licencia MIT.

## Enlaces

- Hugging Face: https://huggingface.co/iamonyx/porte-fidelite
- Modelo ONNX de DINOv3 ViT-S/16: https://huggingface.co/onnx-community/dinov3-vits16-pretrain-lvd1689m-ONNX
- Repositorio hermano de puerta 3D citado en la model card: `iamonyx/gabarits-porte-3d` (URL no disponible en la informacion proporcionada)
