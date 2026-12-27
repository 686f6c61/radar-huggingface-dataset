# liubj01/NBP

## Resumen

NBP (Next Bit Prediction) es un conjunto de modelos preentrenados de compresión de geometría de nubes de puntos, publicado por el autor liubj01 y asociado al artículo de investigación del mismo nombre presentado en IEEE TPAMI 2026. El modelo aborda la compresión de nubes de puntos LiDAR y de geometría densa mediante la predicción del siguiente bit del flujo de ocupación, un enfoque que permite tanto decodificación sin pérdidas como con pérdidas a partir de un mismo fichero de pesos.

La familia incluye dos variantes principales: un modelo denso de 1.248.497 parámetros, entrenado durante 30 épocas sobre ShapeNet voxelizado, y modelos específicos para LiDAR (conjuntos Ford y KITTI) en configuraciones cartesiana y esférica. Cada checkpoint es un state dictionary de PyTorch que se utiliza tanto para codificar como para decodificar, y la decodificación del bitstream se realiza de forma independiente.

Su relevancia radica en que la compresión de nubes de puntos es un cuello de botella crítico para vehículos autónomos, robótica y transmisión de datos 3D; NBP ofrece una alternativa aprendida al estándar de compresión geométrica, con variantes ligeras para entornos con restricciones de cómputo. El repositorio acaba de publicarse (0 descargas, 0 likes en el momento de la consulta) y no incluye información sobre licencia ni idiomas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de predicción del siguiente bit (next bit prediction) sobre representación de ocupación, implementada en PyTorch; la arquitectura exacta (transformer, CNN, etc.) no está detallada en la información disponible |
| Parámetros totales | 1.248.497 (modelo denso); no disponible para las variantes LiDAR |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica / no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (procesa geometría 3D, no texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch state dictionary (`.pth`); se distribuye además un fichero `weights.sha256` para verificación de integridad |

## Arquitectura y entrenamiento

NBP se basa en la predicción del siguiente bit aplicada a la codificación de geometría de nubes de puntos. El modelo recibe coordenadas XYZ y predice los bits sucesivos del flujo de ocupación; los atributos de entrada, el orden de los puntos y la multiplicidad de puntos duplicados se descartan durante el procesamiento. Para LiDAR se emplean tres checkpoints cooperativos: `occupancy.pth`, `density.pth` y un checkpoint de residuos específico por variante (por ejemplo `residual_k9_c64.pth` en cartesiano o `residual_k13.pth` en esférico para NBP, y `residual_k5.pth` / `residual_k9.pth` para NBP-light). El mapeo esférico cuantiza las coordenadas cartesianas incluso cuando se codifican todos los bits esféricos.

El modelo denso se entrenó durante 30 épocas sobre ShapeNet voxelizado y soporta modos sin pérdidas y con pérdidas. Los checkpoints cartesianos k5 disponibles se guardaron en la época 220 para Ford y en la época 12 para KITTI. No se detalla en la información proporcionada el número de tokens o muestras de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de refuerzo o ajuste fino.

## Capacidades

- Compresión y descompresión de geometría de nubes de puntos 3D a partir de coordenadas XYZ.
- Compresión sin pérdidas y con pérdidas con el mismo checkpoint (modelo denso).
- Compresión de nubes de puntos LiDAR en dos representaciones: cartesiana y esférica.
- Variantes ligeras (NBP-light) con checkpoints de menor complejidad para escenarios con menos recursos.
- Decodificación independiente del bitstream mediante un script dedicado.
- Evaluación sobre frames PLY individuales mediante interfaz de línea de comandos.
- Verificación de integridad de pesos mediante SHA-256.
- Capacidades de generación de texto, visión, tool calling, agentes o multilingüismo: no aplica (el modelo es exclusivamente de compresión geométrica).

## Casos de uso

- Compresión de nubes de puntos LiDAR en vehículos autónomos: el modelo puede codificar los escaneos LiDAR de cada frame usando los checkpoints específicos de KITTI o Ford, reduciendo el ancho de banda necesario para transmisión o almacenamiento en el vehículo.
- Teleoperación y conducción remota: la decodificación independiente del bitstream permite reconstruir la nube de puntos en el centro de control a partir de los bits transmitidos, con representación cartesiana o esférica según la convención del receptor.
- Almacenamiento de datasets 3D: el modelo denso permite archivar secuencias de nubes de puntos voxelizadas (por ejemplo, capturas de 8iVFB y Owlii) en modo sin pérdidas o con pérdidas según el presupuesto de almacenamiento.
- Investigación en compresión de geometría: los checkpoints preentrenados sirven como punto de partida para reproducir los resultados del artículo TPAMI 2026 y para comparar frente a códecs geométricos clásicos usando el mismo flujo de evaluación.
- Integración en pipelines de robótica: la evaluación por frame PLY permite insertar la codificación y decodificación en un pipeline de percepción que necesite transmitir mapas 3D entre robot y estación base.
- Despliegue en dispositivos con cómputo limitado: las variantes NBP-light (checkpoints residuales k5 y k9) reducen la complejidad del modelo, lo que las hace adecuadas para plataformas embebidas donde no cabe la variante completa.
- Validación de integridad en producción: el fichero `weights.sha256` permite verificar los pesos descargados antes de desplegar el códec en un entorno productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo denso tiene 1.248.497 parámetros, lo que sugiere una huella de memoria muy reducida, pero no se especifican requisitos concretos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: el modelo se distribuye como state dictionary de PyTorch y se ejecuta mediante el repositorio oficial (scripts `nbp_codec.py` y configuraciones YAML); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un códec geométrico).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NBP (liubj01/NBP) | 1.248.497 (denso); no disponible (LiDAR) | no aplica | sin datos en la información disponible | no disponible | Hugging Face (0 descargas al consultar) |
| Otros códecs de compresión de nubes de puntos | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al tratar geometría 3D, el comportamiento puede variar según el dominio de los datos (denso frente a LiDAR) y la convención de coordenadas.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la reconstrucción con pérdidas introduce error geométrico controlado por el modo de codificación.
- Limitaciones de procesamiento: el modelo codifica únicamente geometría XYZ; descarta atributos de entrada, orden de puntos y multiplicidad de duplicados, por lo que no es adecuado si se necesitan esos metadatos.
- El mapeo esférico cuantiza las coordenadas cartesianas, incluso cuando se codifican todos los bits esféricos, lo que puede afectar a la precisión esperada en ese modo.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial; conviene consultar el repositorio antes de desplegar.
- Caveat de producción: los checkpoints cartesianos k5 se guardaron en épocas distintas según el dataset (época 220 en Ford, época 12 en KITTI), lo que puede implicar niveles de convergencia desiguales entre variantes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario que respalde su estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/liubj01/NBP
- Artículo IEEE TPAMI 2026: https://ieeexplore.ieee.org/abstract/document/11328862/
- Repositorio de código NBP: https://github.com/USTC-iVC-3D-Group/NBP
