# KVC899/DoodleOS

## Resumen

DoodleOS 1.0 no es un modelo de inteligencia artificial, sino una distribucion de sistema operativo de escritorio basada en Debian 13, publicada en Hugging Face bajo el identificador KVC899/DoodleOS. El repositorio contiene imagenes ISO arrancables para arquitecturas x86_64 y ARM64, junto con scripts de instalacion para Windows y Linux. El autor es KVC899 y el proyecto se distribuye a traves de su propio sitio web, doodleos.kvchub.com.

El sistema incluye componentes de escritorio como busqueda tipo Spotlight, Launchpad, un centro de control, una tienda de aplicaciones y proteccion antivirus integrada. Ademas, menciona una funcion opcional de IA que se ejecuta localmente en el propio equipo, aunque la model card no especifica que modelo, arquitectura ni pesos concretos utiliza dicha funcionalidad.

Por tanto, esta ficha no puede tratar el artefacto como un modelo de lenguaje: no hay parametros, contexto, tokenizador ni pesos en formato safetensors o GGUF. La informacion disponible describe un producto de sistema operativo, y los apartados tecnicos habituales de una ficha de modelo se marcan como no disponibles cuando corresponde. Es relevante ahora unicamente como ejemplo de publicacion de artefactos de software no-ML en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una distribucion Linux basada en Debian 13) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica que cada paquete de Debian conserva su propia licencia) |
| Formato de pesos | no disponible (el repositorio contiene imagenes ISO: doodleos-1.0-amd64.iso y doodleos-1.0-arm64.iso, 1,7 GB cada una) |

## Arquitectura y entrenamiento

No aplica. DoodleOS es una imagen de sistema operativo construida sobre Debian 13, con dos variantes: amd64 (Intel/AMD x86_64) y arm64 (equipos ARM64 y maquinas virtuales sobre Macs con Apple Silicon). Cada ISO ocupa 1,7 GB y el repositorio completo 3,4 GB. No existe proceso de entrenamiento, dataset ni ajuste por RLHF/DPO asociado al artefacto.

Los requisitos declarados son un equipo con UEFI, 4 GB de memoria (8 GB si se usa la funcion de IA), 32 GB de disco y compatibilidad con Secure Boot activado. La instalacion se puede realizar desde memoria USB con balenaEtcher o Rufus en modo DD, o sin USB mediante los scripts from-windows.ps1 (PowerShell como administrador) y from-linux.sh (sudo sh). Se proporcionan sumas SHA-256 para verificar las descargas.

## Capacidades

- Arranque e instalacion en equipos UEFI x86_64 y ARM64.
- Entorno de escritorio con busqueda tipo Spotlight, Launchpad, centro de control y tienda de aplicaciones.
- Proteccion antivirus integrada, segun la model card.
- Funcion opcional de IA local que requiere 8 GB de memoria; el modelo subyacente no se especifica.
- Verificacion de integridad de las ISO mediante SHA-256.
- Instalacion sin USB desde Windows (PowerShell) y desde Linux (shell).
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Evaluacion de escritorios Linux: probar DoodleOS en una maquina virtual ARM64 o x86_64 antes de instalarlo en hardware real, usando el modo "Try or install" sin modificar el disco.
- Despliegue en equipos de bajo recursos: instalacion en portatiles con 4 GB de RAM y 32 GB de disco, aprovechando que Secure Boot puede permanecer activo.
- Entornos educativos: distribucion con interfaz simplificada (Spotlight, Launchpad, App Store) para usuarios poco familiarizados con Linux.
- Laboratorios de seguridad: uso de la proteccion antivirus integrada y de la opcion de IA local para escenarios de privacidad sin conexion.
- Automatizacion de instalaciones: empleo de from-windows.ps1 y from-linux.sh para preparar instalaciones de forma desatendida en flotas de equipos.
- Pruebas de compatibilidad ARM64: validacion de software en maquinas virtuales sobre Macs con Apple Silicon.
- Archivado y reproduccion de entornos: conservacion de las ISO con sus hashes para reconstruir el entorno exacto en el futuro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de IA, no aplican metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Memoria: 4 GB minimo; 8 GB si se activa la funcion de IA local.
- Disco: 32 GB de espacio libre.
- Firmware: UEFI con Secure Boot compatible (puede permanecer activado).
- Arquitecturas: x86_64 (Intel/AMD) y ARM64 (incluidas maquinas virtuales sobre Apple Silicon).
- Almacenamiento de instalacion: memoria USB de al menos 2 GB para escribir la ISO con balenaEtcher o Rufus en modo DD.
- GPU recomendadas: no disponible (no se documentan requisitos de GPU).
- Opciones de despliegue: instalacion nativa, maquina virtual o arranque en modo live; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Producto | Base | Arquitecturas | Tamano ISO | Licencia | Requisitos |
|---|---|---|---|---|---|
| DoodleOS 1.0 | Debian 13 | amd64, arm64 | 1,7 GB por ISO | no disponible (paquetes con licencias individuales) | UEFI, 4 GB RAM, 32 GB disco |
| Ubuntu Desktop | Debian/Ubuntu | amd64, arm64 | no disponible en esta ficha | licencias libres por paquete | no disponible en esta ficha |
| Linux Mint | Ubuntu/Debian | amd64 | no disponible en esta ficha | licencias libres por paquete | no disponible en esta ficha |

La comparacion se limita a distribuciones de escritorio, ya que no existe un modelo de IA comparable en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse con criterios de parametros, contexto o benchmarks de LLM.
- La licencia no esta declarada de forma explicita; la model card remite a las licencias individuales de cada paquete de Debian, lo que exige revision legal antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de adopcion ni auditoria externa.
- La funcionalidad de IA local no especifica modelo, pesos, licencia ni requisitos de GPU, lo que impide evaluar su privacidad y rendimiento.
- El proyecto depende de un unico autor y de un sitio web externo; no se documentan procesos de seguridad, firma de paquetes ni actualizaciones.
- Las fechas de creacion y actualizacion del repositorio (diciembre de 2026) son posteriores a la fecha habitual de consulta, lo que conviene verificar.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de idioma porque no aplica a un sistema operativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KVC899/DoodleOS
- ISO amd64: https://huggingface.co/KVC899/DoodleOS/resolve/main/doodleos-1.0-amd64.iso
- ISO arm64: https://huggingface.co/KVC899/DoodleOS/resolve/main/doodleos-1.0-arm64.iso
- Script de instalacion desde Windows: https://huggingface.co/KVC899/DoodleOS/resolve/main/from-windows.ps1
- Script de instalacion desde Linux: https://huggingface.co/KVC899/DoodleOS/resolve/main/from-linux.sh
- Sitio web y guia de instalacion: https://doodleos.kvchub.com
- balenaEtcher: https://etcher.balena.io
- Codigo fuente de paquetes Debian: https://sources.debian.org
- Snapshot de Debian: https://snapshot.debian.org
