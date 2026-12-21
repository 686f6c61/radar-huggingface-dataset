# HorizonRobotics/HWM-0-Mind2Act

## Resumen

HWM-0-Mind2Act es un modelo de política robótica (world model) publicado por HorizonRobotics bajo el identificador `HorizonRobotics/HWM-0-Mind2Act`. Se presenta como un snapshot de pesos HWM entrenados hasta 50k pasos con EMA, acompañado de un VAE de vídeo congelado, un codificador de texto congelado, la configuración de inferencia, normalizaciones de observación y acción, y la cinemática del enlace X5. El pipeline declarado es `robotics` y la librería es `hwm`.

El modelo está pensado para el entorno de benchmark Mind2Act: actúa como política de control que consume observaciones y texto y produce acciones, integrándose con el servicio XPolicyLab para lanzar cada caso de benchmark. Su relevancia es la de un world model de robótica open source con pesos y artefactos de inferencia completos, aunque la información pública es muy escasa.

El repositorio ocupa 17,3 GB y el snapshot se descarga en el directorio `model/` del checkout de inferencia, con verificación mediante `SHA256SUMS`. No se han publicado detalles sobre arquitectura interna, número de parámetros, licencia ni idiomas en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | World model HWM con VAE de vídeo congelado y codificador de texto congelado (detalles de la red no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (también incluye `config.json`, `inference.yaml` y `SHA256SUMS`) |
| Pipeline | robotics |
| Librería | hwm |
| Tamaño del repositorio | 17,3 GB |
| Checkpoint | HWM 50k EMA |
| Cinemática | X5 link kinematics |
| Fecha de creación | 2026-12-04 |
| Última actualización | 2026-12-15 |
| Descargas | 23 |
| Likes | 0 |

## Arquitectura y entrenamiento

La información disponible describe un world model denominado HWM que combina un VAE de vídeo congelado, un codificador de texto congelado y unos pesos de política entrenados hasta 50k pasos con EMA (media móvil exponencial). El snapshot incluye además la configuración de inferencia (`config.json` e `inference.yaml`), las normalizaciones de observación y acción, y la cinemática del enlace X5, lo que indica que el modelo opera sobre observaciones visuales y textuales y emite acciones en el espacio de control del robot.

No se disponen datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones técnicas concretas más allá de la propia naturaleza de world model con VAE de vídeo y codificador de texto congelados. La librería `hwm` y el launcher propietario que lee `inference.yaml` son los mecanismos de ejecución documentados.

## Capacidades

- Generación de acciones robóticas a partir de observaciones y texto (pipeline `robotics`).
- Integración con el servicio XPolicyLab para ejecutar casos de benchmark Mind2Act.
- Uso de un VAE de vídeo congelado para codificar observaciones visuales.
- Uso de un codificador de texto congelado para condicionar la política con instrucciones en lenguaje natural.
- Aplicación de normalizaciones de observación y acción incluidas en el snapshot.
- Uso de la cinemática del enlace X5 para la interpretación de acciones.
- Tool calling, function calling, agentes multi-paso, capacidades multilingües, visión general, audio y modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de políticas robóticas en benchmark Mind2Act: el modelo se descarga en el directorio `model/` del checkout de inferencia y se lanza con XPolicyLab para cada caso de benchmark, lo que permite reproducir resultados de forma estandarizada.
- Control de un robot con cinemática X5: el snapshot incluye la cinemática del enlace X5 y las normalizaciones de acción, de modo que las acciones emitidas pueden mapearse directamente al espacio de control del robot.
- Investigación en world models de robótica: al incluir VAE de vídeo y codificador de texto congelados, el modelo sirve como base para experimentar con representaciones visuales y textuales en tareas de manipulación.
- Generación de trayectorias condicionadas por texto: el codificador de texto congelado permite condicionar la política con instrucciones en lenguaje natural para tareas de manipulación.
- Reproducción de checkpoints intermedios: al ser un snapshot de 50k pasos con EMA, es útil para comparar el efecto del entrenamiento y del promediado EMA frente a otros checkpoints del mismo proyecto.
- Integración en pipelines de investigación con verificación de integridad: el snapshot incluye `SHA256SUMS`, lo que permite validar los pesos antes de ejecutar inferencia en entornos de laboratorio.
- Prototipado de servicios de inferencia robótica: el launcher lee `inference.yaml` y `config.json`, lo que facilita desplegar el modelo como servicio XPolicyLab en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 17,3 GB, por lo que se requiere al menos espacio en disco equivalente y VRAM suficiente para cargar los pesos en el formato safetensors.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servicio XPolicyLab mediante el launcher que lee `inference.yaml`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (world models de robótica con pipeline `robotics` y librería `hwm`).

## Limitaciones y advertencias

- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni las restricciones de redistribución.
- No se documentan los idiomas soportados ni el comportamiento multilingüe del codificador de texto.
- No se dispone de información sobre sesgos, alucinación o robustez fuera del dominio de entrenamiento.
- El modelo está acoplado a la librería `hwm` y al servicio XPolicyLab, lo que limita su portabilidad a otros frameworks de inferencia.
- El snapshot está diseñado para descargarse en el directorio `model/` del checkout de inferencia del código fuente emparejado; usarlo fuera de ese contexto puede requerir ajustes no documentados.
- La cinemática X5 y las normalizaciones incluidas están específicamente calibradas para el robot X5, por lo que no son directamente transferibles a otras plataformas.
- El número de descargas (23) y de likes (0) indica una adopción muy baja y poca validación comunitaria.
- No hay resultados de benchmarks publicados que permitan evaluar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-Mind2Act
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
