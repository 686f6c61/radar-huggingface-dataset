# ncsu-digital-manufacturing/teeth_retainer_v2

## Resumen

Teeth Retainer v2 no es un modelo de inteligencia artificial, sino un activo de simulación 3D publicado en Hugging Face por el grupo ncsu-digital-manufacturing (Universidad Estatal de Carolina del Norte). Se trata de una escena OpenUSD para NVIDIA Isaac Sim que reproduce una célula de trabajo con cinta transportadora, mesa óptica Thorlabs, soporte y sensor estéreo Stereolabs ZED X, junto con una malla de escaneo de una férula dental (retainer). El repositorio incluye únicamente geometría y configuración de simulación: no contiene pesos neuronales, políticas entrenadas, código de entrenamiento ni resultados de evaluación.

El propósito declarado es explorar flujos de manipulación robótica y fabricación de férulas dentales dentro de Isaac Sim. La geometría de la férula se distribuye como activo USD local generado a partir de un escaneo STL incluido, con 1.385.355 triángulos y 702.614 vértices únicos, escalada a unas dimensiones locales de aproximadamente 64,1 × 16,2 × 53,0 mm. La escena referencia activos externos alojados en la colección de Isaac 5.0 de NVIDIA.

Es relevante para investigadores en robótica y gemelos digitales (digital twins) de fabricación que necesiten un entorno reproducible para probar percepción, planificación de agarre o publicación de cámaras vía ROS 2. Conviene subrayar que el nombre del archivo incluye `ur5`, pero la capa raíz inspeccionada no define ni referencia ningún robot UR5/UR5e, por lo que no debe asumirse que exista un manipulador o un controlador funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (activo de simulación OpenUSD; no es una red neuronal) |
| Parametros totales | No disponible (no contiene pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | en (metadatos del repositorio) |
| Licencia | No disponible (no especificada en el repositorio inspeccionado) |
| Formato de pesos | No aplica; formatos de activo: USDC (binario), USDA (texto), STL |
| Tipo de activo | Escena OpenUSD con escaneo STL adjunto |
| Escena principal | `ur5_teeth_v2.usd` (USDC) y `ur5_teeth_v2.usda` (texto), ~55 KB cada una |
| Malla de la férula | `retainer_scan.usdc` (17,9 MB), `retainer_scan.usda` (67,4 MB), `retainer_scan.stl` (69,3 MB) |
| Geometría de la férula | 1.385.355 triángulos; 702.614 vértices únicos; ~64,1 × 16,2 × 53,0 mm |
| Sistema de coordenadas | Z arriba; una unidad de escena = un metro |
| Línea de tiempo | Inicio 0; fin 1.000.000; 60 time codes por segundo |
| Física | Escena PhysX; 240 pasos de física por segundo; detección continua de colisiones; dinámicas GPU desactivadas |
| Entorno | Cinta transportadora, mesa Thorlabs, soporte y referencias al sensor Stereolabs ZED X |
| Integración de cámara | Nodos OmniGraph de Isaac Sim para creación de render products y publicación de cámara ROS 2 |
| Evidencia de software | Captura incluida con Isaac Sim Full 6.0.1; URLs externas apuntan a activos de Isaac 5.0; compatibilidad no verificada |
| Tamaño del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. El repositorio es un conjunto de activos de simulación: una escena OpenUSD en formato binario USDC con equivalente en texto USDA, y una malla de férula dental derivada de un escaneo STL. Las coordenadas del escaneo se multiplicaron por 0,001 para coincidir con la escala de malla del URDF suministrado, lo que produce las dimensiones locales indicadas. El material amarillo de la férula se almacena en los activos USD de la férula, no en el STL, que contiene solo geometría.

La escena incorpora ajustes de física PhysX a 240 pasos por segundo con detección continua de colisiones y dinámicas GPU desactivadas, y nodos OmniGraph para la creación de render products y la publicación de cámara ROS 2. Los activos externos referenciados (cinta transportadora `ConveyorBelt_A06.usd`, mesa `table_instanceable.usd`, soporte `stand.usd` y sensor `ZED_X.usdc`) se resuelven contra la colección de Isaac 5.0 de NVIDIA. Los archivos USDA se verificaron como equivalentes de capa completa a sus contrapartes binarias en el momento de su generación, pero la escena USDA sigue requiriendo el USDC de la férula por la referencia relativa `./meshes/retainer_scan/retainer_scan.usdc`.

## Capacidades

- Representación de una célula de trabajo de fabricación en Isaac Sim con cinta transportadora, mesa, soporte y sensor estéreo.
- Carga de una malla de férula dental de alta densidad (1,38 M de triángulos) con material propio.
- Simulación física con PhysX a 240 Hz y detección continua de colisiones.
- Publicación de cámara mediante nodos OmniGraph y puente ROS 2 (grafo en `/World/stand/ZED_X_01/ActionGraph`).
- Creación de render products para captura de imágenes sintéticas.
- Base para experimentos de percepción, agarre y planificación sobre geometría dental real escaneada.
- No incluye: políticas entrenadas, pesos, código de entrenamiento, tool calling, razonamiento, generación de texto ni capacidades de lenguaje.

## Casos de uso

- Generación de datos sintéticos para visión: renderizar la férula sobre la cinta con la cámara ZED X para producir imágenes etiquetadas de entrenamiento de detectores de piezas dentales.
- Investigación en agarre robótico: usar la malla de alta densidad para estudiar puntos de agarre y estabilidad de presas sobre geometría irregular y pequeña.
- Validación de gemelos digitales de fabricación: reproducir una célula de producción de férulas y comparar el comportamiento simulado con el de la línea real.
- Pruebas de integración ROS 2: verificar la publicación de topics de cámara y la configuración del puente antes de desplegar en hardware.
- Docencia en simulación robótica: emplear la escena como ejercicio guiado de configuración de física, materiales y sensores en Isaac Sim.
- Análisis geométrico y metrológico: cargar el STL o el USDA para inspeccionar la malla del escaneo y estudiar tolerancias dimensionales.
- Prototipado de percepción estéreo: aprovechar la referencia al sensor ZED X para probar algoritmos de profundidad en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluación de políticas, métricas de éxito de manipulación ni comparativas de rendimiento.

## Requisitos de hardware

- No aplica VRAM para inferencia de modelo; los requisitos vienen de Isaac Sim.
- GPU NVIDIA con soporte RTX recomendada para Isaac Sim (A100, H100, RTX 4090, RTX 3090, entre otras); no se especifican requisitos mínimos en el repositorio.
- La escena desactiva dinámicas GPU en PhysX, por lo que la simulación física se ejecuta en CPU.
- El repositorio ocupa 1,7 GB; se recomienda espacio en disco adicional para la caché de activos externos de NVIDIA.
- Despliegue mediante Isaac Sim (versión de referencia en la captura: Full 6.0.1) y el puente ROS 2 de Isaac Sim.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Activo | Tipo | Contenido | Licencia | Disponibilidad |
|---|---|---|---|---|
| Teeth Retainer v2 (ncsu-digital-manufacturing) | Escena OpenUSD + malla STL | Célula de trabajo y férula dental | No disponible | Hugging Face |
| Activos de Isaac Sim de NVIDIA (ConveyorBelt_A06, ThorlabsTable, ZED_X) | Activos USD de props y sensores | Componentes de entorno | Sujeta a términos de NVIDIA | Colección de activos de Isaac 5.0 |
| Modelos robóticos URDF/UR5e de Universal Robots | Descripciones cinemáticas | Robot manipulador | Sujeta a términos del fabricante | Repositorios públicos |

No se dispone de otros activos comparables de férulas dentales para simulación en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no contiene pesos ni políticas.
- El nombre incluye `ur5`, pero la capa raíz no define ni referencia ningún robot UR5/UR5e; no debe asumirse manipulador ni controlador funcional.
- Varios render products guardados apuntan a una jerarquía `/World/ur5e/ZED_X/...` inexistente; otros apuntan al sensor en `/World/stand/ZED_X_01/...`. Hay que seleccionar prims de cámara válidos.
- El frame ID de la cámara está definido como `turtle` y varias entradas del grafo carecen de valor explícito en la capa raíz.
- La compatibilidad con Isaac Sim no ha sido verificada; la captura muestra la versión 6.0.1 mientras que los activos externos son de Isaac 5.0.
- Las dimensiones físicas de la férula no se han medido de forma independiente.
- La licencia no está especificada, lo que impide confirmar el uso comercial.
- Los archivos USDA y USDC son copias separadas; editar uno exige reexportar el otro para mantener la coherencia.
- Es necesario revisar errores de resolución de activos y de grafos, y configurar la geometría de colisión antes de iniciar la simulación.
- Idioma de la documentación: inglés.

## Enlaces

- Hugging Face: https://huggingface.co/ncsu-digital-manufacturing/teeth_retainer_v2
- Activos externos de Isaac 5.0 (prefijo referenciado): https://omniverse-content-staging.s3-us-west-2.amazonaws.com/Assets/Isaac/5.0/Isaac/
- Cinta transportadora: https://omniverse-content-staging.s3-us-west-2.amazonaws.com/Assets/Isaac/5.0/Isaac/Props/Conveyors/ConveyorBelt_A06.usd
- Mesa Thorlabs: https://omniverse-content-staging.s3-us-west-2.amazonaws.com/Assets/Isaac/5.0/Isaac/Props/Mounts/ThorlabsTable/table_instanceable.usd
- Soporte: https://omniverse-content-staging.s3-us-west-2.amazonaws.com/Assets/Isaac/5.0/Isaac/Props/Mounts/Stand/stand.usd
- Sensor Stereolabs ZED X: https://omniverse-content-staging.s3-us-west-2.amazonaws.com/Assets/Isaac/5.0/Isaac/Sensors/Stereolabs/ZED_X/ZED_X.usdc
