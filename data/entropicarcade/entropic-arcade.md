# entropicarcade/Entropic-Arcade

## Resumen

Entropic Arcade es un videojuego para Android distribuido a traves de un repositorio de Hugging Face, desarrollado por el usuario entropicarcade. No se trata de un modelo de lenguaje, sino de una aplicacion empaquetada como APK (70,7 MB) acompanada de bloques de datos de juego de 2,93 GB que el lanzador descarga y verifica en el dispositivo. El juego puede ejecutarse sin conexion una vez completada la descarga, y dispone tambien de una version jugable en navegador.

El proyecto incluye componentes auxiliares alojados en el mismo espacio de Hugging Face: Aura Link (un Space), Aura voice (un modelo Piper Medium para sintesis de voz) y Radio voices (un modelo Piper de 400 voces). La ficha se centra en el paquete principal, ya que la informacion disponible sobre arquitectura de modelo, parametros o contexto no existe: el repositorio contiene artefactos de juego, no pesos de red neuronal.

Es relevante para desarrolladores interesados en distribucion de juegos offline en Android mediante repositorios de modelos, verificacion de integridad con SHA256SUMS y actualizaciones incrementales gestionadas por lanzador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (aplicacion Android, no modelo de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | APK (Android) + bloques de datos de juego; SHA256SUMS para verificacion |

## Arquitectura y entrenamiento

No se dispone de informacion sobre arquitectura de red neuronal, datos de entrenamiento ni tecnicas de ajuste. El repositorio contiene un APK firmado de 70,7 MB y un conjunto de bloques de datos de 2,93 GB que el lanzador descarga, pausa, reanuda y verifica mediante sumas SHA-256. El tamano total del repositorio es de 3,0 GB.

Los componentes de voz asociados (Aura voice y Radio voices) emplean el motor Piper para sintesis de voz, segun los nombres de los repositorios enlazados. No se detallan voces, idiomas adicionales ni tamanos de esos modelos en la informacion proporcionada.

## Capacidades

- Ejecucion de un videojuego en Android 10 o superior con ARM64 y OpenGL ES 3.2.
- Descarga y verificacion de bloques de datos de juego dentro de la aplicacion, con pausa y reanudacion.
- Modo offline completo tras la verificacion de los ficheros.
- Actualizaciones opcionales con notas de version; opcion de conservar la version actual.
- Persistencia de partidas y ajustes en el dispositivo.
- Version jugable en navegador mediante entropicarcade.com.
- Compatibilidad opcional con la libreria de seguimiento VITURE.
- Sintesis de voz mediante los modelos Piper enlazados (Aura voice y Radio voices).

## Casos de uso

- Distribucion de juegos offline en Android: el lanzador descarga los 2,93 GB de datos de juego y permite jugar sin conexion tras la verificacion, util para entornos con conectividad intermitente.
- Pruebas de compatibilidad en dispositivos: el APK declara requisitos concretos (Android 10+, ARM64, OpenGL ES 3.2) y advierte de posibles problemas con paginas de memoria de 16 KB en la libreria VITURE, lo que facilita planificar matrices de prueba.
- Actualizaciones incrementales: el lanzador ofrece actualizaciones opcionales con notas de version y permite quedarse en la version actual, adecuado para despliegues escalonados.
- Integracion de voz sintetica: los modelos Piper enlazados permiten anadir locucion o radio al juego sin depender de servicios en la nube.
- Verificacion de integridad en pipelines de distribucion: SHA256SUMS cubre APK, catalogo de actualizaciones y bloques de juego, lo que permite automatizar comprobaciones antes de publicar.
- Version web como demo: la version en navegador sirve para evaluar el juego sin instalar el APK ni descargar los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: al menos 5 GB libres tras la instalacion; la descarga de datos de juego ocupa 2,93 GB y las actualizaciones que reemplazan datos requieren espacio para una copia adicional.
- Sistema operativo: Android 10 o superior.
- CPU: ARM64.
- GPU: OpenGL ES 3.2.
- Memoria RAM: no disponible.
- VRAM: no aplica (no es un modelo de lenguaje).
- Opciones de despliegue: instalacion del APK en dispositivo Android; version web en navegador; los modelos Piper asociados pueden desplegarse con el runtime Piper.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado modelos o proyectos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Idioma declarado: solo ingles (en).
- Alpha no probada en todos los dispositivos; la libreria VITURE puede tener compatibilidad limitada en dispositivos con paginas de memoria de 16 KB.
- APKs de desarrollo anteriores usan una clave de firma distinta; desinstalar sin respaldar las partidas provoca perdida de datos.
- Requiere al menos 5 GB libres y mantener la aplicacion abierta durante la descarga inicial de 2,93 GB.
- Las actualizaciones que reemplazan datos de juego necesitan espacio adicional para una copia durante la instalacion.
- Sin datos de rendimiento, latencia ni requisitos de RAM publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/entropicarcade/Entropic-Arcade
- Descarga del APK: https://huggingface.co/entropicarcade/Entropic-Arcade/resolve/main/Entropic-Arcade.apk?download=true
- Version en navegador: https://entropicarcade.com/
- Aura Link (Space): https://huggingface.co/spaces/entropicarcade/Aura-Link
- Aura voice (Piper Medium): https://huggingface.co/entropicarcade/Aura-Custom-Piper-Medium
- Radio voices (Piper 400): https://huggingface.co/entropicarcade/Entropic-Arcade-Radio-400-Piper
